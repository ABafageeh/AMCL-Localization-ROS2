# AMCL Localization in ROS 2 Simulation

A university robotics project that tests Adaptive Monte Carlo Localization (AMCL) with a TurtleBot3 Burger in ROS 2 Humble, Gazebo, and Nav2. The project compares localization behavior under different AMCL particle settings and initial-pose conditions using a repeated programmed route.

## Project overview

The experiments use the same programmed movement route and collect synchronized data from `/odom` and `/amcl_pose`.

| Experiment | Configuration |
|---|---|
| E0 – Default | Default AMCL particle settings; initial pose set in RViz2 |
| E1 – Reduced particle range | `min_particles = 50`, `max_particles = 100` |
| E2 – Incorrect initial pose | Initial pose set approximately 1 m from the previous AMCL estimate and rotated by about 45°; the true displacement was not independently verified |

The ROS 2 package includes a route driver that publishes velocity commands and an error logger that records position difference, heading difference, and estimated position standard deviations.

## Repository contents

```text
AMCL_Localization_Project_2442823/
├── AMCL_Localization_Report_2442823.pdf
├── E0_run1.csv
├── E0_run2.csv
├── E1_run1.csv
├── E1_run2.csv
├── E2_run1.csv
├── E2_run2.csv
├── plot_runs.py
└── loc_study/
    ├── package.xml
    ├── setup.py
    ├── setup.cfg
    ├── resource/
    ├── test/
    ├── plot_runs.py
    └── loc_study/
        ├── __init__.py
        ├── error_logger.py
        └── route_driver.py
```

## Requirements

- Ubuntu 22.04
- ROS 2 Humble
- Gazebo and a TurtleBot3 simulation setup
- Nav2 and the TurtleBot3 ROS 2 packages
- Python 3

The simulator, map, robot model, and Nav2 localization setup must be running before using the route driver or logger. Those simulation assets and launch configurations are not included in this repository.

## Build the ROS 2 package

Place the `loc_study` folder inside the `src` directory of a ROS 2 workspace:

```bash
mkdir -p ~/amcl_ws/src
cp -r loc_study ~/amcl_ws/src/
cd ~/amcl_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select loc_study
source install/setup.bash
```

## Run the nodes

With the TurtleBot3 simulation and Nav2 setup already running, start the route driver:

```bash
ros2 run loc_study route_driver
```

In a separate terminal, start the logger and choose an output CSV filename:

```bash
ros2 run loc_study error_logger --ros-args -p out:=E0_run1.csv
```

Repeat the experiment with the relevant AMCL configuration and initial pose, changing the output filename for each run. The submitted CSV files contain the six recorded runs.

## Recorded data

The logger writes the following columns:

| Column | Description |
|---|---|
| `time` | Elapsed time from the first accepted AMCL sample |
| `pos_err` | Euclidean difference between the AMCL and odometry x/y positions |
| `yaw_err` | Wrapped difference between the AMCL and odometry heading |
| `std_x`, `std_y` | Position standard deviations calculated from the AMCL covariance |

## Results and interpretation

The submitted report includes the experiment method, recorded run summaries, error-over-time plots, discussion, and warm-up activities. The recorded values varied between runs and did not show a consistent benefit from reducing the particle count.

**Measurement limitation:** the submitted logger compares the AMCL map-frame position directly with the raw `/odom` position. It does not apply the required conversion of odometry into the map frame using the documented spawn pose `(-2.0, -0.5, yaw 0)`. Therefore, the reported position differences are indicative only; they are not valid map-frame ground-truth localization errors. The results cannot establish true localization accuracy or prove recovery from the incorrect initial pose. The report discusses this limitation and recommends correcting the frame conversion and collecting complete, repeatable runs.

## Report

See [`AMCL_Localization_Report_2442823.pdf`](AMCL_Localization_Report_2442823.pdf) for the full project report and figures.

## Project information

- **Project:** AMCL Localization in ROS 2 Simulation
- **Platform:** ROS 2 Humble
- **Robot:** TurtleBot3 Burger
- **Tools:** Gazebo, Nav2, RViz2, Python
- **Type:** Individual university project
