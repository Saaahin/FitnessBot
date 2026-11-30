from google import genai
import os
from dotenv import load_dotenv
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

for model in client.models.list():
    print(model.name)
def program(weight,height,age,gender):
    prompt = f"Порекомендуй программу пользователю который весит {weight} килограмм ему {age} лет и рост {height} сантиметров, а пол {gender} "
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )
        print(response.text)

    except Exception as e:
        print("Error:", e)
def advance():
    prompt = f""

