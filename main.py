from netmiko import ConnectHandler
import src.connection_utils as ConnectionUtils
import src.session_utils as SessionUtils

# Display a brief banner message.
SessionUtils.PrintBanner("Configure network devices over SSH")
SessionUtils.SendErrorPrompt(5, "Launching session...", False)

# Attempt to define each connection parameter.
connection_parameters = ConnectionUtils.ConnectionParameters(0)

try:
    ConnectionUtils.SetHostIP(connection_parameters)
    ConnectionUtils.SetDevice(connection_parameters)
    ConnectionUtils.SetCredentials(connection_parameters)
except:
    SessionUtils.SendErrorPrompt(3, "\nException thrown while defining connection parameters.", True)

target_device = {
    "device_type": connection_parameters.device,
    "host": connection_parameters.host,
    "username": connection_parameters.credentials[0],
    "password": connection_parameters.credentials[1]
}

# Initate a remote connection to the target device and clear parameter data from memory.
try:
    SessionUtils.ClearTerminal()
    SessionUtils.SendErrorPrompt(2, f"Initiating remote connection: {target_device[1]}")
    connection = ConnectHandler(**target_device)
    del connection_parameters
    del target_device
except:
    SessionUtils.SendErrorPrompt(
        5, 
        "SSH connection could not be established (Device unreachable or invalid parameters).",
        True
    )

# Deploy commands or configurations.
connection.send_command("configure terminal")

# Gracefully terminate the session and erase connection data from memory.
connection.disconnect()
del connection