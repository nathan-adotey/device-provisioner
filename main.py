from netmiko import ConnectHandler
from netmiko import NetmikoAuthenticationException
from netmiko import NetmikoTimeoutException

import src.connection_utils as ConnectionUtils
import src.session_utils as SessionUtils

# Display a brief banner message.
SessionUtils.PrintBanner("Configure network devices over SSH")
SessionUtils.SendErrorPrompt(5, "Launching session...", False)

# Attempt to define each connection parameter.
connection_parameters = ConnectionUtils.ConnectionParameters(0)

try:
    connection_parameters.SetHostIP(connection_parameters)
    connection_parameters.SetDevice(connection_parameters)
    connection_parameters.SetCredentials(connection_parameters)

except Exception as e:
    SessionUtils.SendErrorPrompt(3, f"\nFailed to define connection parameters: {e}", True)

target_device = {
    "device_type": connection_parameters.device,
    "host": connection_parameters.host,
    "username": connection_parameters.credentials[0],
    "password": connection_parameters.credentials[1]
}

# Initate a remote connection to the target device.
try:
    SessionUtils.ClearTerminal()
    SessionUtils.SendErrorPrompt(2, f"Initiating remote connection: {target_device[1]}")

    # Deploy commands or configurations.
    with ConnectHandler(**target_device) as connection:
        del target_device
        del connection_parameters
        commands = [
            "configure terminal"
        ]
        output = connection.send_config_set(commands)
        print(output)

        # Gracefully terminate the session.
        connection.disconnect()
        del connection
        SessionUtils.SendErrorPrompt(3, f"\nSuccess! The session will terminate shortly.", True)

    
# Exception handle for failed authentication attempts.
except NetmikoAuthenticationException:
    SessionUtils.SendErrorPrompt(5, "Authentication failed. Incorrect username and/or password.", True)

# Exception handle for session timeouts.
except NetmikoTimeoutException:
    SessionUtils.SendErrorPrompt(5, "Connection timed out. Verify the host IP and/or SSH reachability.", True)

# Exception handle for all other errors.
except Exception as e:
    SessionUtils.SendErrorPrompt(5, f"Unexpected SSH error: {e}", True)