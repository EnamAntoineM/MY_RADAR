# This is where we check the configuration file --- passes if it matches our conventions.
# We do not accept negative values in the configuration, it'd be a hassle to manage given
# how we do the parsing --- later
from src.error import error


def line_splitter(conflines):
    # Here we're going to split the lines into individual elements according to the pattern ' ' or '\t'
    # So we will obtain a list of list of elements for each lines
    # The next step will be to cast every element to an integer
    # And then we will get a list of list of integers
    final_split = []
    for line in conflines:
        line_split = []
        element = ""
        separator = True
        for i in range(0, len(line)):
            if line[i] == " " or line[i] == "\t":
                if separator == 0:
                    line_split.append(float(element))
                    element = ""
                separator = True
                continue
            else:
                separator = False
                element += line[i]
        line_split.append(float(element))
        final_split.append(line_split)
    return final_split


def line_checker(conflines):
    # first we're adding the \n to the last element of the list.
    last = conflines.pop(-1) + "\n"
    conflines.append(last)

    # Next let's separate the various line into Planes and Towers lists --- we will quit if we find something else.
    planes = []
    towers = []
    for line in conflines:
        if line[0] != "A" and line[0] != "T":
            print(
                "my_radar: Only planes and towers are allowed in the configuration file, try again!"
            )
            error(84)
        elif line[0] == "A":
            tail = -1
            for i in range(1, len(line)):
                if line[i] == "/":
                    tail = i - 1
                    break
            planes.append(line[1:tail])
        elif line[0] == "T":
            tail = -1
            for i in range(1, len(line)):
                if line[i] == "/":
                    tail = i - 1
                    break
            towers.append(line[1:tail])
    print("my_radar: Planes and Towers lists successfully created!")

    # Good, now we want to check whether we only have spaces ' ' of tabulations '\t' between the various elements of the lines.
    # Let's start with the planes. The planes configuration has 6 integers and a letter indicator at the beginning.
    # We have removed the letter indicator from the line for easier manipulation
    # For the plane lines, we must have 6 alternations of numeric values and ' ' or '\t'.
    print("my_radar: Checking planes configuration line...")
    for plane in planes:
        same = False
        count = 0
        for i in range(0, len(plane)):
            if (plane[i] == " " or plane[i] == "\t") and same == 0:
                count += 1
                same = True
            elif plane[i].isnumeric():
                same = False
            else:
                print("my_radar: Invalid configuration file, try again!")
                error(84)
        if count != 6:
            print("my_radar: Invalid configuration file, try again!")
            error(84)
    print("my_radar: Plane lines check done!")
    # Plane lines check done :)

    # Now let's move on to the towers. Here it's the same concept again.
    # But now we got 3 integers and 1 letter indicator. That makes 3 alternations of numeric values and ' ' or '\t'
    print("my_radar: Checking towers configuration line...")
    for tower in towers:
        same = False
        count = 0
        for i in range(0, len(tower)):
            if (tower[i] == " " or tower[i] == "\t") and same == 0:
                count += 1
                same = True
            elif tower[i].isnumeric():
                same = False
            else:
                print("my_radar: Invalid configuration file, try again!")
                error(84)
        if count != 3:
            print("my_radar: Invalid configuration file, try again!")
            error(84)
    print("my_radar: Tower lines check done!")
    # Tower lines check done

    print("my_radar: Configuration file validity check successful!")
    return planes, towers


def config_parser(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as conf:
            print("my_radar: Configuration file opened successfully!")
            conflines = [conf.readline()]
            while True:
                line = conf.readline()
                if not line:
                    break
                conflines.append(line)
            print("my_radar: Configuration lines retrieved successfully!")

            print("my_radar: Checking validity of configuration lines...")
            str_planes, str_towers = line_checker(conflines)
            print("my_radar: Configuration lines valid!")

            print(
                "my_radar: Splitting the lines into array of individual components..."
            )
            print("my_radar: Plane lines splitting...")
            final_plane_conflines = line_splitter(str_planes)
            print("my_radar: Plane lines splitting successful!")

            print("my_radar: Tower lines splitting...")
            final_tower_conflines = line_splitter(str_towers)
            print("my_radar: Tower lines splitting successful!")

            return final_plane_conflines, final_tower_conflines

    except FileNotFoundError:
        print("my_radar: Configuration file not found, try again!")
        error(84)
    except IsADirectoryError:
        print("my_radar: A directory was provided instead of a configuration file")
        error(84)
    except PermissionError:
        print(
            "my_radar: Insufficient permission to open the configuration file, try again!"
        )
        error(84)
    except UnicodeDecodeError:
        print("my_radar: Configuration file decoding error, try again!")
        error(84)
    except OSError as e:
        print(f"my_radar: {e}, try again!")
        error(84)
