
# # print("hello world")
# # name = "jay"
# # #age = 3
# # name = "jay1234"
# # print("name:",name)

# # first_name = "Jay"
# # last_name = "chotaliya"
# # full_name = first_name + " " + last_name
# # print(full_name)

# # long_dash = "-" * 20
# # print(long_dash)
# # #

# # is_ready = True

# # age = 15
# # can_vote = age >= 18  
# # print(can_vote)

# # score = 55
# # passed = score > 60 
# # print(passed)

# # #

# # age = 25
# # has_licence = True
# # drunk = True

# # can_drive = age >= 16 and has_licence and not drunk
# # print(can_drive)

# # ##

# # name = "jay"
# # string = f"hi! my name is {name}"
# # print(string)

# # ###

# # text = "Python Programming"

# # print(text.lower())      # "python programming"
# # print(text.upper())      # "PYTHON PROGRAMMING"
# # print(text.title())    
# # ##

# # first_name = "Jane"
# # last_name = "Doe"

# # # Using +
# # full_name = first_name + " " + last_name  # "Jane Doe"

# # # Using f-strings (modern Python way!)
# # greeting = f"Hello, This is {first_name}!"  # "Hello, Jane!"

# # # Multiple variables
# # age = 25
# # intro = f"I'm {first_name} and I'm {age} years old"
# # print(greeting)
# # print(intro)

# # ###

# # message = "I love Python programming with Python"

# # # Check if something exists
# # print("Python" in message)        # True
# # print(message.startswith("I"))   # True
# # print(message.endswith("Python")) # True

# # # Find position
# # print(message.find("Python"))    
# # print(message.count("Python"))    

# # # Replace
# # new_message = message.replace("Python", "JavaScript")
# # print(new_message)


# # ##
# # temp = int(input("Enter temperature: "))

# # if temp < 10:
# #     print("Extremely Cold")
# # elif 11 <= temp <= 20:
# #     print("Cold")
# # elif 21 <= temp <= 30:
# #     print("Great")
# # elif 31 <= temp <= 35:
# #     print("Warm")
# # elif 36 <= temp <= 40:
# #     print("Hot")
# # elif temp > 40:
# #     print("Severe")
# # else:
# #     print("Invalid temperature")

# # ##

# # for i in range(10):
# #     print("Hello")


# # # Count from 1 to 5
# # for i in range(1, 6):
# #     print(i)
# # # Output: 1, 2, 3, 4, 5

# # # Count by 2s
# # for i in range(0, 10, 2):
# #     print(i)
# # # Output: 0, 2, 4, 6, 8

# # ##
# # ##
# # age = 23
# # has_votercard = True
# # has_license = False
# # my_list = ["jay", 18, age, "voter_card" , has_votercard, "licence" , has_license]
# # print("my_list", my_list)

# # age = my_list[2]
# # print(age) 
# # ##

# # colors = ["red", "blue", "green"] 
# # for color in colors: 
# #     print(f"I like {color}")

# # print("Second color is", colors[-2])

# # ##
# # my_list.append("chotaliya")
# # print(my_list)

# # my_list.remove(has_votercard)
# # print(my_list)
# # ##





# # fruits = ["apple", "banana", "orange"]

# # # Change an item
# # fruits[0] = "mango"
# # print(fruits)  # ["mango", "banana", "orange"]

# # # Add items
# # fruits.append("grape")      # Add to end
# # fruits.insert(1, "kiwi")    # Insert at position

# # # Remove items
# # fruits.remove("banana")     # Remove by value
# # last = fruits.pop()        # Remove and return last
# # del fruits[0]   ##       


# # ###


# # person = {
# #     "name" : "johny",
# #     "last_name" : "Sins",
# #     "age" : 42,
# #     "proffesion" : "Multiple roles",
# #     "country" : "canada"
# # }
# # print(person)
# # person["proffesion"] = "pervert"
# # person["costar"] = "Eva Addams"
# # del person["country"]
# # person
# # ##

# # # Empty set (careful!)
# # empty_set = set()  # NOT {} - that's a dict!

# # # Set with values - both ways work
# # numbers = {1, 2, 3, 4, 5}

# # fruits = set(["apple", "banana", "orange"])
# # print(fruits)

# # # From a list (removes duplicates)
# # scores = [85, 90, 85, 92, 90]
# # unique_scores = set(scores)  # {85, 90, 92}





# # #################################################################



# # # def xyz():
# # #     print("I want to be Billionaire by 2030.")
# # #     print("I meant to do it, what ever it takes.")

# # # xyz()

# # # def room_temp():
# # #     temp = 22
# # #     if temp > 25:
# # #         print("It's hot out here!, stay home.")
# # #     else:
# # #         print("You're fine, enjoy the weather")

# # # room_temp()

# # # #
# # # def greet(name, last_name):
# # #     print(f"hello {name} {last_name}")


# # # greet("kabir", "patel")
# # # ##
# # # def calculate_tax(amount, tax_rate):
# # #     tax = amount * (tax_rate / 100)
# # #     total = amount + tax
# # #     print("Amount:", amount)
# # #     print("Tax:", tax)
# # #     print("Total:", total)

# # # # Taking input from user
# # # amount = float(input("Enter amount: "))
# # # tax_rate = float(input("Enter tax rate (%): "))

# # # calculate_tax(amount, tax_rate)

# # # ##

# # # def code_return(a,b) :
# # #     return a - b
# # # result = code_return(a=4,b=5)
# # # print(result*0.01)

# # # #

# # # def area_calc(width, height):
# # #     area = width * height
# # #     area = area * 1.05
# # #     return area
# # # result = area_calc(44,20)
# # # print(f"Area of that particuler room is {result}")

# # # ##

# # # def double(number):
# # #     return number * 2

# # # # Store in variable
# # # result = double(5)

# # # # Use in expressions
# # # total = double(5) + double(3)  # 10 + 6 = 16
# # # print(total)
# # # # Pass to other functions
# # # print(total + double(10))  # 20

# # # # Use in conditions
# # # if double(2) > 10:
# # #     print("Big number!")
# # # else:
# # #     print("chutiya")

# # # ##

# # # def get_greeting_print(name):
# # #     print(f"Hello, {name}!")  # Just displays

# # # # def get_greeting_return(name):
# # # #     return f"Hello, {name}!"  # Gives back value

# # # # Can't use print version's output
# # # message = get_greeting_print("Alice")  # Prints but returns None
# # # print(message)  # None

# # # # Can use return version's output
# # # message = get_greeting_return("Alice")  # Returns the string
# # # print(message.upper())  # HELLO, ALICE!

# # # #


# # #################################################################3

# # # # import math

# # # # root = math.sqrt(25)
# # # # print(root)


# # # # from math import sqrt,pi

# # # # sqrt(9025)


# # # import random

# # # number = random.randint(11, 20)
# # # choice = random.choice(["apple", "orange"])

# # # from datetime import datetime, date, time

# # # print(datetime.now())


# # # import os
# # # current_dir = os.getcwd()
# # # print(current_dir)

# # import pandas as pd
# ####################################################################################################################




# import requests

# # We need coordinates to get weather data
# latitude = 00.4502   # Paris latitude
# longitude = 10.11   # Paris longitude

# # Build the API URL with our parameters
# url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# # Make the request
# response = requests.get(url)
# data = response.json()

# print(data)

# type(data)

# # import pandas as pd

# # df = pd.json_normalize(data)
# # print(df)

# data["current"]
# temperature = data['current']['temperature_2m']
# print(f"Temperature in Surat: {temperature}°C")
# # Output: Temperature in Paris: 20.0°C


# ################################


# import requests
# from datetime import datetime, timedelta

# # Calculate dates
# today = datetime.now()
# week_ago = today - timedelta(days=7)

# # Format dates for API (YYYY-MM-DD)
# start_date = week_ago.strftime("%Y-%m-%d")
# end_date = today.strftime("%Y-%m-%d")

# # Get Paris weather for past week
# url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

# response = requests.get(url)
# data = response.json()
# print(data)

class ironman:
    def __init__(self, country, movie, enemy):
        self.country = country
        self.movie = movie
        self.enemy = enemy

class modi:
    def __init__(self, country, party):
        self.country = country
        self.party = party

ironman1 = ironman(country="US", movie="ironman1_2_3", enemy="Thanos")
print(ironman1.enemy)
