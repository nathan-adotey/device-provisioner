import src.session_utils as SessionUtils
import ipaddress
import getpass

# Registry of compatible devices/platforms.
class ConnectionParameters:
    def __init__(self, index: int):
        self.devices = (
            "aruba_os", "arista_eos", "ciena_saos",
            "cisco_asa", "cisco_ios", "cisco_nxos",
            "cisco_xe", "cisco_xr", "dell_os10",
            "dell_sonic", "extreme_exos", "juniper_junos",
            "linux", "nokia_sros", "mikrotik_routeros",
            "ubiquiti_edgerouter", "zpe_nodegrid"
        )
        self.device = "cisco_ios"
        self.host = "10.0.0.1"
        self.credentials = ("root", "1234567890")
        self.index = index

def SetHostIP(object: ConnectionParameters):
    while True:
        try:
            SessionUtils.ClearTerminal()
            ip = input("Enter a valid IPv4 address: ")
            object.host = str(ipaddress.IPv4Address(ip))
            print(object.host)
            del ip
            break

        except ValueError:
            SessionUtils.SendErrorPrompt(1, f"{ip} is not a valid address.", False)
            continue


def SetDevice(object: ConnectionParameters):
    while True:
        SessionUtils.ClearTerminal()
        try:
            for device in object.devices:
                print(f"[{object.devices.index(device) + 1}] {device}")

            sel = int(input(f"\nChoose from one of the following platforms above: "))
            object.device = object.devices[sel - 1] if sel in range(1, len(object.devices)) else "cisco_ios"
            del sel
            break

        except ValueError: # Clear the terminal and restart prompt.
            SessionUtils.SendErrorPrompt(1, "Invalid selection.", False)
            continue

def SetCredentials(object: ConnectionParameters):
    while True:
        try:
            SessionUtils.ClearTerminal()
            username = input("Username: ")
            password = getpass.getpass(f"Enter the password for {object.credentials[0]}: ")
            object.credentials = (username, password)
            del username
            del password
            break

        except ValueError:
            SessionUtils.SendErrorPrompt(1, "Invalid credentials.", False)
            continue