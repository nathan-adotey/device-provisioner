from netmiko import ConnectHandler
import src.connection_utils as ConnectionUtils
import src.session_utils as SessionUtils

# Print banner message.
SessionUtils.PrintBanner("Configure network devices over SSH")
SessionUtils.SendErrorPrompt(5, "Launching session...", False)

# Construct connection object.
connection = ConnectionUtils.ConnectionParameters()

# Define parameters.
try:
    ConnectionUtils.SetHostIP(connection)
    ConnectionUtils.SetDevice(connection)
    ConnectionUtils.SetCredentials(connection)
except:
    SessionUtils.SendErrorPrompt(
        3,
        "\nException thrown while attempting to define connection parameters.",
        True
    )