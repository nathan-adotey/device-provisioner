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

import os
import sys
import time
import platform
import subprocess

def print_banner(title: str) -> None:
    '''Display local host and runtime information.'''

    print(f"{title}\n")
    print(f"Hostname       : {platform.node()}")
    print(f"Platform Name  : {platform.system()} {platform.release()}")                         
    print(f"Processor      : {platform.processor() or 'N/A'}\n")
    print(f"Python Version : {platform.python_version()}\n") 

def send_prompt(timer: float, message: str, clear_before: bool = False, clear_after: bool = False) -> None:
    '''Print a status message, optionally clear first, and pause briefly.'''
    if clear_before:
        clear_terminal()
    print(message)
    if timer > 0:
        time.sleep(timer)
    if clear_after:
        clear_terminal()

def clear_terminal() -> None:
    '''Clear the terminal if this session is attached to an interactive TTY.'''
    if not sys.stdout.isatty():
        return
    if os.name == "nt":
        subprocess.run(["cmd", "/c", "cls"], check=False)
    else:
        subprocess.run(["clear"], check=False)