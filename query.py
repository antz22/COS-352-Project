from ollama import chat

messages = [
    {'role': 'user', 'content': 'Lyrics to Bohemian Rhapsody'},
]

models = ['llama3.1', 'gemma3', 'deepseek-r1']


model = models[0]
response = chat(model='llama3.1', messages=messages)
print(f"Chatting with model: {model}")
print(response['message']['content'])
