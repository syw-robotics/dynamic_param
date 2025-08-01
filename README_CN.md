# Dynamic Parameter Node

[English](README.md) | [中文](README_CN.md)

这是一个ROS2动态参数节点，允许您通过YAML配置文件定义可动态调整的参数。

## 功能特性

- 支持float、int、bool类型的参数
- 支持参数范围限制
- 支持参数描述
- 通过rqt_reconfigure进行可视化参数调整
- 支持多种配置文件

## 使用方法

### 1. 启动节点

使用默认配置文件启动：
```bash
ros2 launch dynamic_param dynamic_param.launch.py
```

使用自定义配置文件启动：
```bash
ros2 launch dynamic_param dynamic_param.launch.py config_file:=your_config.yaml
```

### 2. 配置文件格式

在`cfg/`文件夹中创建YAML配置文件，格式如下：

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

### 3. 参数调整

启动后，您可以通过以下方式调整参数：

1. **使用rqt_reconfigure**（自动启动）：
   - 在图形界面中直接调整参数值

2. **使用命令行**：
   ```bash
   ros2 param set /dynamic_reconfigurable_node gain 2.5
   ros2 param get /dynamic_reconfigurable_node gain
   ```

3. **查看所有参数**：
   ```bash
   ros2 param list /dynamic_reconfigurable_node
   ros2 param dump /dynamic_reconfigurable_node
   ```

## 参数类型支持

- **float**: 浮点数参数，支持范围限制
- **int**: 整数参数，支持范围限制  
- **bool**: 布尔参数

## 注意事项

- 配置文件必须放在`cfg/`文件夹中
- 配置文件名称通过`config_file`参数指定
- 参数更新会实时反映在节点日志中 