from setuptools import find_packages, setup

package_name = 'loc_study'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='robotic414-2442823',
    maintainer_email='robotic414-2442823@todo.todo',
    description='AMCL localization study',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'route_driver = loc_study.route_driver:main',
            'error_logger = loc_study.error_logger:main',
        ],
    },
)
