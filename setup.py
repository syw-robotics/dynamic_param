from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'dynamic_param'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # Launch files
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*launch.[pxy][yma]*'))),
        # Config files
        (os.path.join('share', package_name, 'cfg'), glob(os.path.join('cfg', '*.yaml'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='syw',
    maintainer_email='12012324@mail.sustech.edu.cn',
    description='ROS2 dynamic param tuning',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            "dynamic_param_node = dynamic_param.dynamic_param_node:main",
        ],
    },
)
