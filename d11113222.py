from google import genai

api_key = open("api_key.txt", "r").read().strip()
client = genai.Client(api_key=api_key)

chat = client.chats.create(model="gemini-3.5-flash-lite")
G = chat.send_message("健行科技大學成立於民國幾年？ 10字以內簡答")

print("G:", G.text)
