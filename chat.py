from groq import Groq

client=Groq(api_key="add your api key")

messages=[
    {
        "role":"system","content":"you are not creative"

    }
]
while True:
    user_input=input("You:")
    if user_input=="exit":
        break
    messages.append(
        {"role":"user","content":user_input}
    )
    
    
    response=client.chat.completions.create(
    model="llama3-8b-8192",
    messages=messages,
    temperature=1.0,
   
)
    ai_reply=response.choices[0].message.content
    messages.append(
        {"role":"user","content":ai_reply}
    )
    print("Ai:",ai_reply)
