# Dynamic Parameter Node

[English](README.md) | [中文](README_CN.md)

This is a ROS2 dynamic parameter node that allows you to define dynamically adjustable parameters through YAML configuration files.

## Features

- Support for float, int, bool parameter types
- Parameter range constraints
- Parameter descriptions
- Visual parameter adjustment through rqt_reconfigure
- Support for multiple configuration files

## Usage

### 1. Launch the Node

Launch with default configuration file:
```bash
ros2 launch dynamic_param dynamic_param.launch.py
```

Launch with custom configuration file:
```bash
ros2 launch dynamic_param dynamic_param.launch.py config_file:=your_config.yaml
```

### 2. Configuration File Format

Create YAML configuration files in the `cfg/` folder with the following format:

```yaml
parameters:
  - name: gain
    type: float
    default: 1.0
    description: Gain Param
    range:
      from: 0.0
      to: 100.0
      step: 0.1
    
  - name: threshold
    type: float
    default: 50.0
    description: Threshold Param
    range:
      from: 0.0
      to: 100.0
      step: 2.0
    
  - name: mode
    type: int
    default: 1
    description: Working Mode
    range:
      from: 0
      to: 3
      step: 1
    
  - name: enable_feature
    type: bool
    default: true
    description: Whether enable this feature
```

### 3. Parameter Adjustment

After launching, you can adjust parameters through the following methods:

1. **Using rqt_reconfigure** (automatically launched):
   - Directly adjust parameter values in the graphical interface

2. **Using command line**:
   ```bash
   ros2 param set /dynamic_reconfigurable_node gain 2.5
   ros2 param get /dynamic_reconfigurable_node gain
   ```

3. **View all parameters**:
   ```bash
   ros2 param list /dynamic_reconfigurable_node
   ros2 param dump /dynamic_reconfigurable_node
   ```

## Supported Parameter Types

- **float**: Floating point parameters with range constraints
- **int**: Integer parameters with range constraints
- **bool**: Boolean parameters

## Notes

- Configuration files must be placed in the `cfg/` folder
- Configuration file name is specified through the `config_file` parameter
- Parameter updates are reflected in real-time in the node logs 