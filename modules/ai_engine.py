# import os
# from dotenv import load_dotenv
# from openai import OpenAI

# load_dotenv()

# client = OpenAI(
#     api_key=os.getenv("XAI_API_KEY"),
#     base_url="https://api.x.ai/v1"
# )

# def generate_text(prompt):

#     response = client.chat.completions.create(
#         model="grok-2-latest",
#         messages=[
#             {"role": "user", "content": prompt}
#         ],
#         max_tokens=300
#     )

#     return response.choices[0].message.content