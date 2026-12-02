from google import genai
import os
from dotenv import load_dotenv
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
def program(weight,height,age,gender,aim):
    prompt = f"Порекомендуй программу пользователю который весит {weight} килограмм ему {age} лет и рост {height} сантиметров, а пол {gender}, цель: {aim} "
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
        prompt = f"Дай совет пользователю который весит {weight} килограмм,ему {age} лет и рост {height} сантиметров, а пол {gender}. цель : {aim}"
        response = client.models.generate_content(model = "gemini-3.6-flash", contents = prompt)
        print(response.text)
        print (response.text)
    except Exception as e:
        print("Error: ", e)
def diet(weight,height,age,gender,aim):
    prompt = f"Дай подходящию диету пользователю который весит {weight} килограмм,ему {age} лет и рост {height} сантиметров, а пол {gender}. цель: {aim}"
    try:
        response = client.models.generate_content(model = "gemini-3.5-flash", contents = prompt)
        print (response.text)
    except Exception as e:
        print ("Error: ", e)
def calculate(food,aim):
    prompt = f"Проанализируй еду {food} скажи его КБЖУ и скажи полезно ли она для {aim} пользователя"
    try:
        response = client.models.generate_content(model="gemini-3.5-flash", contents=prompt)
        print(response.text)
    except Exception as e:
        print("Error: ", e)


