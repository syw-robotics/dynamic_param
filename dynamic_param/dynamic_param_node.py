import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import ParameterDescriptor, FloatingPointRange, IntegerRange
from rcl_interfaces.msg import SetParametersResult
from rclpy.parameter import Parameter
import yaml
import os

class DynamicReconfigurableNode(Node):
    def __init__(self):
        super().__init__('dynamic_reconfigurable_node')
        
        # Declare the config_file parameter
        self.declare_parameter('config_file', 'example_config.yaml')
        
        # Setting callback
        self.add_on_set_parameters_callback(self.parameter_callback)
        
        # Get the config file name from ROS parameter
        config_file = self.get_parameter('config_file').get_parameter_value().string_value
        
        # Construct the full path to the config file in cfg folder
        config_path = os.path.join(os.path.dirname(__file__), '..', 'cfg', config_file)
        
        # Load parameters configuration from YAML file
        self.parameters_config = self.load_parameters_config(config_path)
        
        # Declare parameters based on the loaded configuration
        if self.parameters_config:
            self.declare_parameters_from_config()
            self.get_logger().info(f'Loaded parameters configuration from {config_file} successfully')
        else:
            self.get_logger().warn(f'No param configuration YAML file found!')
        
        self.get_logger().info('Dynamic Reconfigurable Node has been started, waiting for parameter updates...')

    def load_parameters_config(self, file_path):
        """Load parameters configuration from a YAML file"""
        if os.path.exists(file_path):
            try:
                with open(file_path, 'r') as f:
                    config = yaml.safe_load(f)
                
                if config and 'parameters' in config:
                    self.get_logger().info(f'{file_path} loaded successfully')
                    return config['parameters']
                else:
                    self.get_logger().warn(f'{file_path} does not contain valid parameters configuration')
                    
            except Exception as e:
                self.get_logger().error(f'Errors occur: {str(e)}')
        else:
            self.get_logger().warn(f'{file_path} does not exist')
        
        return None

    def declare_parameters_from_config(self):
        """Declare parameters based on the loaded configuration"""
        for param_config in self.parameters_config:
            param_name = param_config['name']
            param_type = param_config.get('type', 'float')
            default_value = param_config['default']
            description = param_config.get('description', f'Param: {param_name}')
            
            descriptor = ParameterDescriptor(description=description)
            
            if 'range' in param_config:
                range_config = param_config['range']
                from_val = range_config['from']
                to_val = range_config['to']
                step_val = range_config['step']

                if param_type == 'float':
                    float_range = FloatingPointRange(
                        from_value=from_val,
                        to_value=to_val,
                        step=step_val
                    )
                    descriptor.floating_point_range = [float_range]
                    self.get_logger().debug(f"{param_name} (float): From {from_val} to {to_val}, step {step_val}")
                elif param_type == 'int':
                    from_val = int(from_val)
                    to_val = int(to_val)
                    step_val = int(step_val) if step_val is not None else 1
                    
                    int_range = IntegerRange(
                        from_value=from_val,
                        to_value=to_val,
                        step=step_val
                    )
                    descriptor.integer_range = [int_range]
                    self.get_logger().debug(f"{param_name} (int): From {from_val} to {to_val}, step {step_val}")
            
            self.declare_parameter(param_name, default_value, descriptor)

    def parameter_callback(self, parameters):
        """Callback function to handle parameter updates"""
        for param in parameters:
            self.get_logger().info(f'Param {param.name} updates to: {param.value}')
            
        return SetParametersResult(successful=True)

def main(args=None):
    rclpy.init(args=args)
    node = DynamicReconfigurableNode()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('Node interrupted by user, shutting down...')
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
