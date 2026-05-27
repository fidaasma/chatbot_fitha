Task1:Basic AI Chat System
 
A simple chatbot was made using groq api and python , which responds in multi turn mode and responds using a large language model (here:llama is used)

Problem statement
* accepts user's question 
* send the question to ai model
* return the response to the user
* maintains conversation memory

Approach
* created python virtual environment using venv
* installed groq library
* created api key
* conncted python to api key
* sent single messages to ai 
* made into dynamic inputing using input()
* converted into multi turn mode by using loops
* stored user and assitant messages for conversation memory
* added system messages to control ai behaviour
* observed the change in ai response wrt the system message
* experimented with temperature and max_tokens

Challenges faced and possible improvements
* the chatbot forgets past conversation
sol:appended user and assistant messages to the list which is sent to the ai model
messages.append()
* github blocked repo push
reason: api key was exposed
sol: removed api key from the code
* chatbot's memory disappears after restarting
reason: memory stays only in the respective runtime

How to run?
* clone project repository
* open project folder
* create python virtual environment
* create api key using groq
* install required libraries 
* add the created api key in chat.py
     client=Groq(api_key="add your api key")
* save and run chat.py
* ask questions to bot


Task2: RAG AI System

Built a chatbot which is capable of answering questions from pdf/documents using Retrieval , Augmentation and Generation

Problem statement
* upload files
* user ask question
* retreives required information from the document
* ai processes the information and gives response back

Approach
* upload pdf
* load documents
* chunks documents according to size
* generate embeddings
* store in vectordb(used chroma_db)
* user asks question
* retrieves relevant chunks
* pass chunks and question to AI
*  generate final answer

Challenges faced and possible improvements
* expired keys
sol:regenerated keys
* deprecated groq models: some older ai models(llama) became unavailable
sol:switched to openai/gpt-oss-120b
* lack of chat memory: terminal rag version ended after one prompt
sol:
* vague answers for vague followup prompts:'explain this'  retrieves semantic meaning of this or explain 
sol:increase context size
large improvement may not be there this is drawback of rag
* chromadb reloaded everytime: vector embeddings are added to chromadb everytime when it's executed
sol:load chromadb only if the document's embeddinsg are not there in chromadb
* multiple pdf handling: initially worked with only one pdf
sol: added loading of multiple PDFs
* no logging in early versions: user-ai interactions were not recorder
sol:added chat_log.txt which stores timestamps and conversations
* terminal UI -> Streamlit UI : terminal version is difficult to use
sol:added streamlit interfaaces
add chat layout
* user cant upload documents manually
sol:added an option to manually add doc by user in ui
* uploaded pdfs didnt affected further responses: uploaded pdfs were saved but retrieval is still from older doc
sol:connected uploaded pdfs to embedding pipeline
updated chromadb after uploads
* exposed ai keys when committed to github
sol:added environment variable handling to avoid exposing keys in code.

How to run?
* clone project repository
* create virtual environment
* install dependencies:
     pip install -r reg=quirements.txt
* add api key:
     create a file named .env and add like;
     GROQ_API_KEY=your_groq_api_key
* add pdf files in project folder
* run application:
     streamlit run app.py
* browser opens automatically
* ask questions
