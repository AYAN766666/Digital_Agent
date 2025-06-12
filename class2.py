from dotenv import load_dotenv 
load_dotenv()
import os 
import asyncio 
from agents import AsyncOpenAI , OpenAIChatCompletionsModel , Agent , Runner , RunConfig 
import chainlit as cl 


MODEL_NAME = "gemini-2.0-flash"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

external_clint = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url= "https://generativelanguage.googleapis.com/v1beta/openai/", # ye url jo clint banare hai yo use kare ga
)





model = OpenAIChatCompletionsModel(
    model=MODEL_NAME,
    openai_client=external_clint,
)

config = RunConfig(
    model = model,
    model_provider= external_clint,
    tracing_disabled= True,  # Disable tracing for this run
)


assistant = Agent( 
    name = "Digital Expert",
    instructions= "digital promblm solveing expert ",
    model= model,
)


@cl.on_chat_start 
async def on_chat_start():
    cl.user_session.set("history" , []) 
    await cl.Message(content="Hello from Ayan How can Help you digital").send()



@cl.on_message 
async def main(message : cl.Message): 
    history = cl.user_session.get("history")
    history.append({"role" : "user" , "content" : message.content})

    result = await Runner.run(
        assistant, 
        input=history,
        run_config=config,
    ) 
    history.append({"role": "assistant" , "content" : result.final_output})
    cl.user_session.set("history" , history)
    await cl.Message(content=result.final_output).send()

       

# uv add openai-agents
# .venv\Scripts\activate 
# uv add python-dotenv