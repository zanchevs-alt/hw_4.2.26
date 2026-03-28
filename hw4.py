"""
Question 4 – Post office delivery (f-string)
For a post office delivery, input the following details from the user:

last name
first name
country
city address
zipcode
Fixes & Requirements
The last name string must be uppercase
-- Use a while loop and isupper to validate the last name input
The first name string must be lowercase
-- Use a while loop and islower to validate the first name input
The country string length must be at most 3 letters (for example: US, IL)
-- Use a while loop and isalpha len to validate the country input
The zipcode must contain digits only and be at least 4 digits
-- Use a while loop and isdigit len to validate the zipcode input
Output Format
FOR: COHEN, danny
COUNTRY: IL
ADDRESS: Tel Aviv
ZIPCODE: 12345

Use print(f"...")

FOR: {last-name}, {first-name}
COUNTRY: {country}
ADDRESS: {city address}
ZIPCODE: {zipcode}
"""

last_name = str(input('Please enter your last name (UPPERCASE): '))
while not last_name.isupper():
    last_name = str(input('Please enter your last name (UPPERCASE): '))
first_name = str(input('Please enter your first name (lowercase): '))
while not first_name.islower():
    first_name = str(input('Please enter your first name (lowercase):  '))
country = str(input('Please enter your country (e.g., IL, US): '))
while not (country.isalpha() and len(country) <= 3):
    country = str(input('Please enter your country (e.g., IL, US): '))
city_address = str(input('Please enter your city address: '))
zipcode = input('Please enter your zipcode: ')
while not (zipcode.isdigit() and len(zipcode) >= 4):
    zipcode = input('Please enter your zipcode: ')

print("-" * 20)
print(f"FOR: {last_name}, {first_name}")
print(f"COUNTRY: {country}")
print(f"ADDRESS: {city_address}")
print(f"ZIPCODE: {zipcode}")