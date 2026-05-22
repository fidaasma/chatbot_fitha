Basic AI Chat System
 
A simple chatbot was made using groq api and python , which responds in multi turn mode and responds using a large language model (here:llama is used)

problem statement
accepts user's question 
send the question to ai model
return the response to the user
maintains conversation memory

approach
created python virtual environment using venv
installed groq library
created api key
conncted python to api key
sent single messages to ai 
made into dynamic inputing using input()
converted into multi turn mode by using loops
stored user and assitant messages for conversation memory
added system messages to control ai behaviour
observed the change in ai response wrt the system message
experimented with temperature and max_tokens

challenges faced
* the chatbot forgets past conversation
sol:appended user and assistant messages to the list which is sent to the ai model
messages.append()
* github blocked repo push
reason: api key was exposed
sol: removed api key from the code
* chatbot's memory disappears after restarting
reason: memory stays only in the respective runtime

how to run?
clone project repository
open project folder
create python virtual environment
create api key using groq
install required libraries 
add the created api key in chat.py
     client=Groq(api_key="add your api key")
save and run chat.py
ask questions to bot