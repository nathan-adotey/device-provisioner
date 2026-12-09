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

import ipaddress
import getpass
import src.session_utils as SessionUtils

# Registry of compatible devices/platforms.
class ConnectionParameters:
    DEVICES = (
        "aruba_os", "arista_eos", "ciena_saos",
        "cisco_asa", "cisco_ios", "cisco_nxos",
        "cisco_xe", "cisco_xr", "dell_os10",
        "dell_sonic", "extreme_exos", "juniper_junos",
        "linux", "nokia_sros", "mikrotik_routeros",
        "ubiquiti_edgerouter", "zpe_nodegrid"
    )
    def __init__(self, index: int):
        
        self.device = "cisco_ios"
        self.host = "0.0.0.0"
        self.credentials = ("root", "1234567890")
        self.index = index

    def set_host(self):
        while True:
            try:
                SessionUtils.clear_terminal()
                ip = input("Enter a valid IPv4 address: ")
                self.host = str(ipaddress.IPv4Address(ip))
                print(self.host)
                del ip
                break

            except ValueError:
                SessionUtils.send_prompt(1, f"{ip} is not a valid address.", False)
                continue


    def set_device(self):
        while True:
            SessionUtils.clear_terminal()
            try:
                for device in self.DEVICES:
                    print(f"[{self.DEVICES.index(device) + 1}] {device}")

                sel = int(input(f"\nChoose from one of the following platforms above: "))
                self.device = self.DEVICES[sel - 1] if sel in range(1, len(self.DEVICES)) else "cisco_ios"
                del sel
                break

            except ValueError: # Clear the terminal and restart prompt.
                SessionUtils.send_prompt(1, "Invalid selection.", False)
                continue

    def set_credentials(self):
        while True:
            try:
                SessionUtils.clear_terminal()
                username = input("Username: ")
                password = getpass.getpass(f"Enter the password for {self.credentials[0]}: ")
                self.credentials = (username, password)
                del username
                del password
                break

            except ValueError:
                SessionUtils.send_prompt(1, "Invalid credentials.", False)
                continue