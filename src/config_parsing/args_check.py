# This file is destined to check the input received from the terminal
# It then passes control to another function if everything is right to check the configuration
from src.error import error
from src.config_parsing.parser import parser


def args_check(argc, argv):
    if argc == 0:
        error(0)
    elif argc > 1:
        error(80)
    elif argc == 1:
        if argv[0][0] == "-":
            if argv[0][1] != "h":
                error(1)
            else:
                error(0)
        else:
            parser(
                argv[0]
            )  # Correct argument passing, we hand over control to the configuration file parser
