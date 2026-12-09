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

from netmiko import ConnectHandler
from netmiko import NetmikoAuthenticationException
from netmiko import NetmikoTimeoutException

import src.connection_utils as ConnectionUtils
import src.session_utils as SessionUtils

# Display a brief banner message.
SessionUtils.PrintBanner("Configure network devices over SSH")
SessionUtils.send_prompt(3, "Launching session...", False)

# Attempt to define each connection parameter.
connection_parameters = ConnectionUtils.ConnectionParameters(0)

try:
    connection_parameters.set_host()
    connection_parameters.set_device()
    connection_parameters.set_credentials()

except Exception as e:
    SessionUtils.send_prompt(3, f"\nFailed to define connection parameters: {e}", True)

target_device = {
    "device_type": connection_parameters.device,
    "host": connection_parameters.host,
    "username": connection_parameters.credentials[0],
    "password": connection_parameters.credentials[1]
}

# Initate a remote connection to the target device.
try:
    SessionUtils.clear_terminal()
    SessionUtils.send_prompt(2, f"Initiating remote connection: {target_device[1]}")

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
        SessionUtils.send_prompt(3, f"\nSuccess! The session will terminate shortly.", True)

# Exception handle for failed authentication attempts.
except NetmikoAuthenticationException:
    SessionUtils.send_prompt(5, "Authentication failed. Incorrect username and/or password.", True)

# Exception handle for session timeouts.
except NetmikoTimeoutException:
    SessionUtils.send_prompt(5, "Connection timed out. Verify the host IP and/or SSH reachability.", True)

# Exception handle for all other errors.
except Exception as e:
    SessionUtils.send_prompt(5, f"Unexpected SSH error: {e}", True)