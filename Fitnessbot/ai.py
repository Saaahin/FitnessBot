from google import genai
import os
from dotenv import load_dotenv
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
def program(weight,height,age,gender,aim):
    prompt = f" Recomend aprogramm to user, whose weight is  {weight} kilograms, he is {age} years old, his height is  {height} centimeters, and his gender is  {gender}, aim: {aim} "
    try:
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )
        print(response.text)

    except Exception as e:
        print("Error:", e)
def advance(weight,height,age,gender, aim):
    try:
        prompt = f"give a perfect daily routine to the user, whose weight is {weight} kilograms, the height of the user is {height}, he is {age} years old, the gender is {gender} and aim: {aim} "
        response = client.models.generate_content(model = "gemini-3.6-flash", contents = prompt)
        print(response.text)
        print (response.text)
    except Exception as e:
        print("Error: ", e)
def diet(weight,height,age,gender,aim):
    prompt = f"give a perfect diet to the user, whose weight is {weight} kilograms, height: {height}, age: {age}, gender: {gender}, aim: {aim} "
    try:
        response = client.models.generate_content(model = "gemini-3.5-flash", contents = prompt)
        print (response.text)
    except Exception as e:
        print ("Error: ", e)
def calculate(food,aim):
    prompt = f"analyze the food {food}, calculate its calories and macrons. and tell the user if it is good for the user's aim {aim}"
    try:
        response = client.models.generate_content(model="gemini-3.5-flash", contents=prompt)
        print(response.text)
    except Exception as e:
        print("Error: ", e)


