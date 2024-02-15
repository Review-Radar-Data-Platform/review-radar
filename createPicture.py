import os 
import requests
from openai import OpenAI

# client = OpenAI(api_key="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")


# PROMPT = "A burritto filled with cheese and chili con carne and red peppers"



# response = client.images.generate(
#   model="dall-e-2",
#   prompt=PROMPT,
#   size="256x256",
#   quality="standard",
#   n=1,
# )

# print(response)
# print(response["data"][0]["url"])
response2 = str(response) + "end"
# response = """ImagesResponse(created=1707995210, data=[Image(b64_json=None, revised_prompt=None, url='https://oaidalleapiprodscus.blob.core.windows.net/private/org-ajiv45SzDQ2hWQItTb0H0WRy/user-7HBLw1ggAZ7dwywMkmuP2luH/img-XliwerdLxMhs9KTuwRKeZu4Y.png?st=2024-02-15T10%3A06%3A50Z&se=2024-02-15T12%3A06%3A50Z&sp=r&sv=2021-08-06&sr=b&rscd=inline&rsct=image/png&skoid=6aaadede-4fb3-4698-a8f6-684d7786b067&sktid=a48cca56-e6da-484e-a814-9c849652bcb3&skt=2024-02-15T02%3A24%3A08Z&ske=2024-02-16T02%3A24%3A08Z&sks=b&skv=2021-08-06&sig=LqWx8ZAbgRHf1JBqiL9Muq3S42a6e4AFH6hiWdP9hQ0%3D')])end"""
# image_url = response.data['url']
path1 = response2.split("url='")[1]
image_url = path1.split("')])end")[0]
print(image_url)
#image_url = 'https://oaidalleapiprodscus.blob.core.windows.net/private/org-ajiv45SzDQ2hWQItTb0H0WRy/user-7HBLw1ggAZ7dwywMkmuP2luH/img-XliwerdLxMhs9KTuwRKeZu4Y.png?st=2024-02-15T10%3A06%3A50Z&se=2024-02-15T12%3A06%3A50Z&sp=r&sv=2021-08-06&sr=b&rscd=inline&rsct=image/png&skoid=6aaadede-4fb3-4698-a8f6-684d7786b067&sktid=a48cca56-e6da-484e-a814-9c849652bcb3&skt=2024-02-15T02%3A24%3A08Z&ske=2024-02-16T02%3A24%3A08Z&sks=b&skv=2021-08-06&sig=LqWx8ZAbgRHf1JBqiL9Muq3S42a6e4AFH6hiWdP9hQ0%3D'
img_data = requests.get(image_url).content
with open('burrito_image2.jpg', 'wb') as handler:
    handler.write(img_data)