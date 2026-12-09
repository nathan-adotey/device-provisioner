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

    def SetHostIP(self):
        while True:
            try:
                SessionUtils.ClearTerminal()
                ip = input("Enter a valid IPv4 address: ")
                self.host = str(ipaddress.IPv4Address(ip))
                print(self.host)
                del ip
                break

            except ValueError:
                SessionUtils.SendErrorPrompt(1, f"{ip} is not a valid address.", False)
                continue


    def SetDevice(self):
        while True:
            SessionUtils.ClearTerminal()
            try:
                for device in self.DEVICES:
                    print(f"[{self.DEVICES.index(device) + 1}] {device}")

                sel = int(input(f"\nChoose from one of the following platforms above: "))
                self.device = self.DEVICES[sel - 1] if sel in range(1, len(self.DEVICES)) else "cisco_ios"
                del sel
                break

            except ValueError: # Clear the terminal and restart prompt.
                SessionUtils.SendErrorPrompt(1, "Invalid selection.", False)
                continue

    def SetCredentials(self):
        while True:
            try:
                SessionUtils.ClearTerminal()
                username = input("Username: ")
                password = getpass.getpass(f"Enter the password for {self.credentials[0]}: ")
                self.credentials = (username, password)
                del username
                del password
                break

            except ValueError:
                SessionUtils.SendErrorPrompt(1, "Invalid credentials.", False)
                continue