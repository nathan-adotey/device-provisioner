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

from pathlib import Path
from netmiko import ConnectHandler
from netmiko import NetmikoAuthenticationException
from netmiko import NetmikoTimeoutException

import src.connection_utils as ConnectionUtils
import src.session_utils as SessionUtils

DEFAULT_COMMANDS_FILE = Path("config/commands.txt")

def load_commands(path: Path = DEFAULT_COMMANDS_FILE) -> list[str]:
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    return [
        line.strip()
        for line in lines
        if line.strip() and not line.strip().startswith("#")
    ]

def main() -> int:
    # Display a brief banner message.
    SessionUtils.print_banner("Configure network devices over SSH")
    SessionUtils.send_prompt(2, "Launching session...\n", clear_before=False)

    # Prompt the user to define connection parameters.
    try:
        params = ConnectionUtils.construct_connection_parameters()

    except KeyboardInterrupt:
        SessionUtils.send_prompt(3, "\nOperation cancelled by user.", clear_before=False)
        return 130

    except Exception as e:
        SessionUtils.send_prompt(3, "\nFailed to acquire connection parameters.", clear_before=False)
        return 1

    # Load and validate commands/configurations.
    commands = load_commands()

    if not commands:
        SessionUtils.send_prompt(
            3,
            f"\nNo commands found in {DEFAULT_COMMANDS_FILE}. Nothing to do.",
            clear_before=False
        )
        return 0

    
    netmiko_kwargs = params.to_netmiko_dict()
    SessionUtils.send_prompt(
        2,
        f"Initiating remote connection to {params.host} ({params.device})...",
        clear_before=True,
    )

    try:
        with ConnectHandler(**netmiko_kwargs) as connection:
            if params.secret:
                connection.enable()

            output = connection.send_config_set(commands)
            print(output)

        SessionUtils.send_prompt(2, "\nSuccess! Session completed cleanly.")
        return 0

    except NetmikoAuthenticationException:
        SessionUtils.send_prompt(
            4, "Authentication failed. Check username, password, or enable secret."
        )
        return 1
    except NetmikoTimeoutException:
        SessionUtils.send_prompt(
            4, "Connection timed out. Verify host IP, routing, and SSH reachability."
        )
        return 1
    except Exception as e:
        SessionUtils.send_prompt(4, f"Unexpected SSH error: {e}")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())