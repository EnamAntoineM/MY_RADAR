# This file is to address the possible issues we can encounter during the project
# It associates an error code with the appropriate message
#
# Let's define the meaning of our error codes
# CODES
# 0 --- No argument has been passed to the program, we display the help message
# 1 --- A flag has been passed to the program but the flag is not h, we display the help message
# 80 --- Too many arguments have been passed to the function, we display the help message
# 84 --- Argument correctly passed to the program but the configuration file is defectuous
#
# After displaying error message, exit program with error code
help_message = """ 
Air traffic simulation panel
USAGE
    python3 my_radar.py [OPTIONS] path_to_script
    path_to_script      The path to the script file.
OPTIONS
    -h                  Prints this usage guide and quits.
USER INTERACTIONS
    'L' key             enable/disable hitboxes and areas.
    'S' key             enable/disable sprites.
"""


def error(code):
    if code == 0:
        pass
    elif code == 1:
        print("my_radar: Unrecognized flag, try again!")
    elif code == 84:
        print("my_radar: Invalid configuration file, try again!")
    elif code == 80:
        print("my_radar: Too many arguments, try again!")
    print(help_message)
    quit(code)
