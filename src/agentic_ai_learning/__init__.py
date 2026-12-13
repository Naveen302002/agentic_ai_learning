from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import ChatNVIDIA

load_dotenv()
llm=ChatNVIDIA(model="nvidia/nemotron-3.5-lightning-30b-a3b") #object made of model

response=llm.invoke("Explain agentic ai in a line") #object of response

print(response.content)
# print(type(response.content.text))
