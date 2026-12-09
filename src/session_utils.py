import os
import sys
import time
import platform
import subprocess

def PrintBanner(banner: str):
    '''Displays platform information.'''

    print(f"{banner}\n")
    print(f"Hostname       : {platform.node()}")
    print(f"Platform Name  : {platform.system()} {platform.release()}")                         
    print(f"Processor      : {platform.processor()}\n")
    print(f"Python Version : {platform.python_version()}\n") 

def SendErrorPrompt(timer: int, prompt: str, terminate: bool = False):
    print(prompt)
    time.sleep(timer)
    if terminate == True:
        sys.exit()

def ClearTerminal():
    clear_command = 'cls' if os.name == 'nt' else 'clear'
    subprocess.run(clear_command, shell=True)
    del clear_command