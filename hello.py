

#ejr#
print ("webfuwf")


first_name  = 'Abhishek'

age =35
can_drive = age == 35 and True = True
print(age)


name = 'abhi'
string = f"h there my name is {name}"

name.lower() 


temperature = 45
if temperature>45:
    print("hot")
else:
    print("not hot")


    for i in range(5):
        print (i)

    for i in range(5,10):
        print (i)

    for i in range(1,10,2):
        print (i)

        my_list = ["alice",25,True,""]

        name = my_list[0]
        my_list[2] = False
        my_list.append('grape')
        my_list.insert('iwebi')
        my_list.remove(-1,"grape")
        last = my_list.pop()
        del my_list[2]

        my_dict = {"name" : "Abhi","age" : "24",}
        my_dict["age"]
        del my_list["age"]



# function  windows /
def greet():
    print("hoello")
    
greet()


import numpy
       

    
import requests

# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
# type(response)
data = response.json()

print(data)

data.keys()
