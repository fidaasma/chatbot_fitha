from groq import Groq

client=Groq(api_key="agsk_nNjFvhKnl2XEv46P7YF8WGdyb3FYLDy7HC3i4cRHyv5w5UQQqX5H")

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
    temperature=1.0
    )
   

    ai_reply=response.choices[0].message.content
    messages.append(
        {"role":"user","content":ai_reply}
    )
    print("Ai:",ai_reply)
