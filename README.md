# Network Device SSH Configurator

A simple, lightweight Python CLI utility built on **Netmiko** for interactively configuring multi-vendor network devices over SSH.

## Features

* **Interactive CLI Prompts:** Guided step-by-step setup for target host IPv4 validation, platform selection, and masked credential entry (`getpass`).
* **Multi-Vendor Support:** Pre-configured registry supporting 17 network platforms including Cisco (IOS, IOS-XE, IOS-XR, NX-OS, ASA), Arista EOS, Juniper Junos, Aruba OS, Nokia SR OS, MikroTik RouterOS, Dell OS10/SONiC, and Linux.
* **Cross-Platform Terminal Handling:** Built-in utilities for clearing terminal screens and displaying timed status/error prompts on both Windows and Unix-based systems.
* **Safe SSH Session Management:** Uses Netmiko's `ConnectHandler` to establish connections, deploy configuration sets, and cleanly terminate sessions.

## Project Structure

```text
├── main.py                  # Entry point: orchestrates prompts, SSH connection, and config deployment
└── src/
    ├── connection_utils.py  # ConnectionParameters class, IPv4 validation, platform menu, and credential input
    └── session_utils.py     # Terminal clearing, banner display, and timed status/error prompts
```

## Supported Platforms

| Vendor | Netmiko `device_type` |
| :--- | :--- |
| **Arista** | `arista_eos` |
| **Aruba** | `aruba_os` |
| **Ciena** | `ciena_saos` |
| **Cisco** | `cisco_asa`, `cisco_ios`, `cisco_nxos`, `cisco_xe`, `cisco_xr` |
| **Dell** | `dell_os10`, `dell_sonic` |
| **Extreme** | `extreme_exos` |
| **Juniper** | `juniper_junos` |
| **Linux** | `linux` |
| **MikroTik** | `mikrotik_routeros` |
| **Nokia** | `nokia_sros` |
| **Ubiquiti** | `ubiquiti_edgerouter` |
| **ZPE Systems** | `zpe_nodegrid` |

## Prerequisites

* **Python 3.8+**
* **Netmiko**

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd your-repo-name
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux / macOS
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install netmiko
   ```

## Usage

Run the main script from the root directory:

```bash
python main.py
```

Follow the interactive prompts to:
1. Enter a valid **IPv4 address** for the target device.
2. Select the target **device platform** from the numbered menu.
3. Enter your SSH **username** and **password** (input is hidden for security).

Once connected, the script pushes the defined configuration commands to the device and disconnects cleanly.

## License

This project is open source and available under the [MIT License](LICENSE).
