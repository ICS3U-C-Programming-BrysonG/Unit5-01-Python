#!/usr/bin/env python3
# Created By: Bryson Grant
# Date: 12/01/26
# This program converts celsius to fahrenheit


def celsius_to_fahreheit():

    # Getting the temperature in celsius from the user
    temp_celsius = float(input("Enter your temperature in celsius "))

    # Converting the given temperature to fahrenheit
    temp_fahrenheit = (9 / 5) * temp_celsius + 32

    # Displaying the converted temperature
    print("{} celsius to fahrenheit is {}".format(temp_celsius, temp_fahrenheit))


def main():
    # Calling the function
    celsius_to_fahreheit()


if __name__ == "__main__":
    main()
