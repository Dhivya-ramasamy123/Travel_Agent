from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from src.config.config import GROQ_API_KEY

llm=ChatGroq(
    api_key=GROQ_API_KEY,
    model_name="llama-3.1-8b-instant",
    temperature=0.5,

    )

itineary_prompt = ChatPromptTemplate([
     ("system" , "You are a helpful travel asssistant. Create a day trip itineary for {city} based on user's interest : {interests}. Provide a brief , bulleted itineary"),
     ("human" , "Create a itineary for my day trip")

])

def generate_itinerary(city :str, interests: list[str]) ->str:
    response=llm.invoke(
        itineary_prompt.format_messages(city=city,interests=','.join(interests))
    )
    return response.content