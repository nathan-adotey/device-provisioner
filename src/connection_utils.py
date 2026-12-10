'''
MIT License

Copyright (c) 2026 Nathan Adotey

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
'''

from dataclasses import dataclass

import ipaddress
import getpass
import src.session_utils as SessionUtils

DEVICES: tuple[str, ...] = (
    "aruba_os", "arista_eos", "ciena_saos",
    "cisco_asa", "cisco_ios", "cisco_nxos",
    "cisco_xe", "cisco_xr", "dell_os10",
    "dell_sonic", "extreme_exos", "juniper_junos",
    "linux", "nokia_sros", "mikrotik_routeros",
    "ubiquiti_edgerouter", "zpe_nodegrid"
)

@dataclass(frozen=True)
class ConnectionParameters:
    device: str = ""
    host: str = ""
    username: str = ""
    password: str = ""
    secret: str | None = None

    def to_netmiko_dict(self) -> dict[str, str]:
        payload: dict[str, str] = {
            "device_type": self.device_type,
            "host": self.host,
            "username": self.username,
            "password": self.password,
        }
        if self.secret:
            payload["secret"] = self.secret
        return payload

def construct_connection_parameters() -> ConnectionParameters:
    '''Define the connection parameters for the object.'''
    device = prompt_device()
    host = prompt_host()
    username, password, secret = prompt_credentials()
    return ConnectionParameters(
        device = device,
        host = host,
        username = username,
        password = password,
        secret = secret
    )

def validate_address(address: str) -> str:
    '''Returns a formatted IPv4 address.'''
    return str(ipaddress.IPv4Address(address.strip()))

def prompt_host() -> str:
    '''Returns the IPv4 or IPv6 address of the target device as a formatted string.'''
    while True:
        ip = input("Enter a valid IPv4 address: ").strip

        try:
            return validate_address(ip)

        except ValueError:
            SessionUtils.send_prompt(1, "Invalid address.", clear_after=True)
            continue

def prompt_device() -> str:
    '''Returns the target device platform as a string.'''
    while True:
        print("Supported Platforms:\n")

        for index, device in enumerate(DEVICES, start = 1):
            print(f"    [{index:}] {device}")
        
        sel = input(f"\nChoose a platform within the range: [1-{len(DEVICES)}] (Defaults to Cisco IOS): ").strip()
        if sel == "":
            return "cisco_ios"

        try:
            sel = int(sel)

        except ValueError:
            SessionUtils.send_prompt(1, "Please enter a valid integer.", clear_after=True)
            continue

        if 1 <= sel <= len(DEVICES):
            return DEVICES[sel -1]
        else:
            SessionUtils.send_prompt(1, "Selection out of range.", clear_after=True)
            continue

def prompt_credentials() -> tuple[str, str, str | None]:
    '''Returns the username, password, and optional Privilaged EXEC password.'''
    while True:
        SessionUtils.clear_terminal()
        username = input("Username: ").strip()
        if not username:
            SessionUtils.send_prompt(1, "Username cannot be empty", clear_after=True)
            continue

        password = getpass.getpass(f"Enter the password for {username}: ").strip()
        if not password:
            SessionUtils.send_prompt(1, "Password field cannot be empty.", clear_after=True)
            continue

        secret = getpass.getpass("Enter the password to enter Privilaged EXEC mode (leave blank if not required): ")
        return username, password, secret or None