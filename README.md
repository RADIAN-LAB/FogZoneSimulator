# Fog Zone Simulator

A distributed fog computing simulation framework that models task offloading and scheduling in fog-edge-cloud environments. This simulator enables researchers to study resource allocation, task scheduling algorithms, and performance optimization in fog computing architectures.

## 🏗️ Architecture Overview

The simulator consists of three main distributed components that communicate via socket connections:

### Core Components

- **UE (User Equipment)**: Simulates edge devices and user equipment that generate computational tasks
- **Broker**: Acts as a central coordinator for task scheduling and resource allocation decisions
- **Resource**: Manages fog zones, cloud resources, and executes the actual task scheduling

```
┌─────────────┐    Socket    ┌─────────────┐    Socket    ┌─────────────┐
│     UE      │◄────────────►│   Broker    │◄────────────►│  Resource   │
│  (Port: -)  │              │  (Port: 1)  │              │  (Port: 3)  │
└─────────────┘              └─────────────┘              └─────────────┘
```

## 🚀 Features

- **Multi-Zone Fog Computing**: Simulates multiple fog zones with configurable resources
- **Dynamic Device Addition**: Supports runtime addition of new edge devices
- **Task Offloading Strategies**: Implements various offloading algorithms (edge, fog, cloud, hybrid)
- **Workflow Support**: Compatible with scientific workflows (e.g., Montage)
- **Performance Metrics**: Comprehensive calculation and analysis of execution metrics
- **Excel Output**: Automated generation of results in Excel format
- **Configurable Parameters**: Extensive configuration options via INI files

## 📋 Prerequisites

- Python 3.7+
- Required Python packages:
  - `numpy`
  - `pandas`
  - `tabulate`
  - `openpyxl` (for Excel output)
  - `configparser`

## 🛠️ Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd fogZoneSimulator
```

2. Install required dependencies:
```bash
pip install numpy pandas tabulate openpyxl configparser
```

## ⚙️ Configuration

The simulator uses `config.ini` for configuration. Key parameters include:

### Global Settings
```ini
[Global]
repeat=1                    # Number of simulation repetitions
offloading=6               # Offloading strategy (0-6)
```

### Offloading Strategies
- `0`: Edge + Fog + Cloud
- `1`: Edge + Fog
- `2`: Edge + Cloud  
- `3`: Edge only
- `4`: Cloud only
- `5`: Fog only
- `6`: Random selection

### UE Configuration
```ini
[UE]
zone=5                     # Number of UE zones
add_device=0              # Number of devices to add dynamically
workflow=Montage_40       # Workflow type
device_e_zone=5           # Devices per zone
```

### Resource Configuration
```ini
[Cloud]
number=10                 # Number of cloud resources

[Fog]
device_e_zone=5          # Fog devices per zone
```

## 🚀 Usage

### Basic Execution

Run the main simulator:
```bash
python main.py
```

This will:
1. Start the Broker and Resource servers
2. Execute the UE simulation
3. Terminate all processes after completion
4. Generate Excel output with results

### Component-wise Execution

You can also run components individually for debugging:

```bash
# Terminal 1 - Start Resource Server
python Resource/main.py

# Terminal 2 - Start Broker Server  
python Broker/main.py

# Terminal 3 - Run UE Simulation
python UE/main.py
```

## 📁 Project Structure

```
fogZoneSimulator/
├── main.py                 # Main orchestrator
├── Config.py              # Global configuration handler
├── config.ini             # Configuration file
├── Broker/                # Broker component
│   ├── main.py            # Broker server
│   └── utilize/           # Broker utilities
│       ├── algorithm/     # Scheduling algorithms
│       └── send_message.py
├── Resource/              # Resource management component
│   ├── main.py            # Resource server
│   └── utilize/           # Resource utilities
│       ├── Algorithms/    # Resource allocation algorithms
│       ├── Calcuation_model/ # Performance calculation
│       ├── Execution/     # Task execution
│       ├── Reource_zone/  # Fog zone management
│       └── Scheduling/    # Task scheduling
└── UE/                    # User Equipment component
    ├── main.py            # UE simulation entry
    ├── Config/            # UE configurations
    │   └── Workflow/      # Workflow definitions
    └── utilize/           # UE utilities
        ├── UE_devices/    # Device simulation
        ├── Task/          # Task generation
        ├── Output/        # Result output
        └── algorithm/     # UE algorithms
```

## 🔄 Simulation Flow

1. **Initialization**: 
   - Resource server creates fog zones and cloud resources
   - Broker initializes scheduling algorithms
   - UE creates device zones and generates tasks

2. **Task Generation**:
   - UE devices generate computational tasks
   - Tasks are assigned to appropriate zones

3. **Scheduling**:
   - Broker receives scheduling requests
   - Resource server executes scheduling algorithms
   - Tasks are allocated to fog/cloud resources

4. **Dynamic Addition**:
   - New devices can join during simulation
   - Resources are dynamically reallocated

5. **Results**:
   - Performance metrics are calculated
   - Results are exported to Excel format

## 📊 Output

The simulator generates comprehensive results including:
- Task execution times
- Resource utilization
- Energy consumption metrics
- Workflow completion statistics
- Zone-wise performance analysis

Results are automatically saved in Excel format for further analysis.

## 🔧 Customization

### Adding New Algorithms
1. Implement algorithm in appropriate `utilize/algorithm/` directory
2. Register algorithm in the respective main component
3. Update configuration options if needed

### Custom Workflows
1. Add workflow definitions in `UE/Config/Workflow/`
2. Update task generator to support new workflow
3. Configure workflow name in `config.ini`

### Performance Metrics
1. Extend calculation models in `Resource/utilize/Calcuation_model/`
2. Update Excel output format in `UE/utilize/Output/`

## 🐛 Troubleshooting

### Common Issues

1. **Port Already in Use**: Ensure ports 1 and 3 are available
2. **Socket Connection Errors**: Check if all components are running
3. **Configuration Errors**: Verify `config.ini` syntax and values
4. **Missing Dependencies**: Install all required Python packages

### Debug Mode
Set logging levels in individual components for detailed debugging information.

## 📚 Research Applications

This simulator is designed for research in:
- Fog computing architectures
- Task offloading strategies  
- Resource allocation algorithms
- Edge-fog-cloud coordination
- Performance optimization
- Energy-efficient computing

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Implement changes with proper documentation
4. Add tests for new functionality
5. Submit a pull request



# 📘 Configuration Guide

This document describes how to define and use the main configuration file (`config.yaml`) used to run the simulator.
It explains the structure of the YAML file, its relation to Pydantic models, and how to load it programmatically.

---

## 🧠 Overview

The `config.yaml` file defines all the parameters required to initialize and run the simulation environment.
It includes **global simulation settings**, **zones** (with UEs and fog nodes), and **cloud resources**.

The file is parsed and validated using the `Configuration` Pydantic model:

```python
import yaml
from models.configuration import Configuration

with open("config.yaml", "r") as f:
    file = f.read()

config = Configuration(**yaml.safe_load(file))
```

---

## 🔧 Global Structure

The YAML file contains the following top-level sections:

| Key       | Type                                    | Description                              |
| --------- | --------------------------------------- | ---------------------------------------- |
| `globals` | `GlobalConfiguration`                   | General simulation parameters.           |
| `zones`   | `List[ZoneConfiguration]`               | Zone definitions including UEs and fogs. |
| `clouds`  | `List[CloudConfiguration]` *(optional)* | List of global cloud devices.            |

---

## 🌍 globals

Defines simulation-wide parameters that control repetition and offloading behavior.

| Field        | Type  | Description                               |
| ------------ | ----- | ----------------------------------------- |
| `repeat`     | `int` | Number of times to repeat the simulation. |
| `offloading` | `int` | Offloading policy or level indicator.     |

**Example:**

```yaml
globals:
  repeat: 1
  offloading: 6
```

---

## 🏙 zones

Each zone represents a portion of the simulated environment that can contain **UEs (User Equipments)** and **Fog nodes**.

| Field       | Type                            | Description                                       |
| ----------- | ------------------------------- | ------------------------------------------------- |
| `zone`      | `bool`                          | Whether this zone is active.                      |
| `repeating` | `int` *(optional, default=1)*   | How many times to repeat this zone configuration. |
| `ue`        | `UeConfiguration` *(optional)*  | Defines UE devices.                               |
| `fogs`      | `FogConfiguration` *(optional)* | Defines fog nodes.                                |

**Example:**

```yaml
zones:
  - zone: true
    repeating: 1
    ue:
      devices:
        - device: true
          specif:
            mips: 1000
            ratepermipscost: 0.6
            con_pow_active: 800
            con_pow_idle: 300
            down_bw: 500
            down_cost: 0.2
            up_bw: 500
            up_cost: 0.2
        - device: true
      add_devices:
        - device: true
    fogs:
      devices:
        - device: true
          repeating: 6
          specif:
            mips: 1500
            ratepermipscost: 0.48
            con_pow_active: 500
            con_pow_idle: 200
            down_bw: 900
            down_cost: 0.1
            up_bw: 900
            up_cost: 0.1
        - device: true
```

---

## 📱 UE Configuration

UE (User Equipment) configuration defines devices that represent end users or edge-level entities.

| Field         | Type                                        | Description                                 |
| ------------- | ------------------------------------------- | ------------------------------------------- |
| `devices`     | `List[UeDevicesConfiguration]`              | List of UE devices.                         |
| `add_devices` | `List[UeDevicesConfiguration]` *(optional)* | Additional devices to be dynamically added. |

### `UeDevicesConfiguration` Fields

| Field           | Type                          | Description                           |
| --------------- | ----------------------------- | ------------------------------------- |
| `device`        | `bool`                        | Whether this UE device is active.     |
| `id`            | `int` *(optional)*            | Unique device ID.                     |
| `repeating`     | `int` *(default=1)*           | Number of repetitions for this UE.    |
| `parentid`      | `int` *(optional)*            | Parent device ID if hierarchical.     |
| `inter_time`    | `float` *(optional)*          | Interaction or inter-arrival time.    |
| `specif`        | `DeviceSpecificConfiguration` | Technical specifications (see below). |
| `workflow`      | `list` *(optional)*           | Task workflow definition.             |
| `workflow_name` | `str` *(optional)*            | Name of the workflow preset.          |

---

## ☁️ Fog and Cloud Configuration

Fog and cloud sections define intermediate and central computing resources respectively.

### Common Fields

| Field       | Type                          | Description                                        |
| ----------- | ----------------------------- | -------------------------------------------------- |
| `device`    | `bool`                        | Whether the resource is active.                    |
| `repeating` | `int` *(default=1)*           | Number of identical instances.                     |
| `specif`    | `DeviceSpecificConfiguration` | Defines computational and network characteristics. |

### Fog Example

```yaml
fogs:
  devices:
    - device: true
      repeating: 3
      specif:
        mips: 2000
        ratepermipscost: 0.4
```

### Cloud Example

```yaml
clouds:
  - device: true
    repeating: 2
    specif:
      mips: 10000
      ratepermipscost: 0.12
      con_pow_active: 2000
      con_pow_idle: 1000
      down_bw: 10000
      down_cost: 0.05
      up_bw: 10000
      up_cost: 0.05
```

---

## ⚙️ DeviceSpecificConfiguration

This section provides the detailed technical parameters of each device.

| Field                   | Type                 | Description                                         |
| ----------------------- | -------------------- | --------------------------------------------------- |
| `mips`                  | `float`              | Processing power (Million Instructions Per Second). |
| `ratepermipscost`       | `float`              | Cost per MIPS unit.                                 |
| `con_pow_active`        | `float`              | Power consumption during active computation.        |
| `con_pow_idle`          | `float`              | Power consumption when idle.                        |
| `down_bw` / `up_bw`     | `float`              | Download / Upload bandwidth (Mbps).                 |
| `down_cost` / `up_cost` | `float`              | Cost per unit of data transferred.                  |
| `down_eng` / `up_eng`   | `float`              | Energy consumption for data transfer.               |
| `memory_size`           | `float`              | Device memory size.                                 |
| `memory_cost`           | `float`              | Memory cost per unit.                               |
| `exist_flag`            | `float` *(optional)* | Availability flag for device presence.              |
| `task_exec_cost`        | `float` *(optional)* | Task execution cost.                                |
| `cost_transfer`         | `float` *(optional)* | Data transfer cost.                                 |
| `inter_time`            | `float` *(optional)* | Time interval or delay parameter.                   |

---

## ✅ Minimal Example

A minimal but valid configuration file:

```yaml
globals:
  repeat: 1
  offloading: 6

zones:
  - zone: true
    ue:
      devices:
        - device: true
          specif:
            mips: 1000
            ratepermipscost: 0.5

clouds:
  - device: true
    specif:
      mips: 8000
      ratepermipscost: 0.1
```

---

## 🧩 Model Hierarchy Diagram

```
Configuration
├── globals : GlobalConfiguration
├── zones : List[ZoneConfiguration]
│   ├── ue : UeConfiguration
│   │   ├── devices : List[UeDevicesConfiguration]
│   │   └── add_devices : List[UeDevicesConfiguration]
│   └── fogs : FogConfiguration
│       └── devices : List[FogDeviceConfiguration]
└── clouds : List[CloudConfiguration]
```

---

## ⚠️ Notes

* Boolean `device` flags enable or disable a resource.
* The `repeating` field simplifies creating multiple identical devices.
* Ensure consistent units across numeric fields (e.g., cost, bandwidth, MIPS).
* All data is automatically validated through Pydantic models.
* Missing optional fields are replaced by defaults defined in the models.

---

**Author:** *Configuration Module Documentation*
**File:** `config.yaml`
**Model:** `Configuration` (Pydantic)

---

