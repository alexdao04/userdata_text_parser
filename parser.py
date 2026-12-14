import re
import sys
import logging

'''TODO: need to parse file into returned URL:USER:PASSWORD (ULP) format per user.
will be returned in order of profile from top to bottom of input file
as specified, sections that cannot be parsed must be logged'''

def url_user_pw_parser(input_text):
    i = 0
    for i in string:
        '''start filtering for url then user then password (in that order)

        if we dont get a match (non-case sensitive) 

        then we export the problematic portions to log file viewer for analysis

        we want to concatenate each profile's individual portions

        and then return it in a clean, user-by-user, line broken format'''
        

def main():
    input_path = sys.argv[1]
    with open(input_path, "r") as file:
        input_text = f.read()

    # above is where we import our input files
    # below controls the arguments for executing this program

    argc = len(sys.argv)

    if argc > 2:
        print("Usage: python3 parser.py <input_file>")
        sys.exit(1)

if __name__ == "__main__":
    main()
