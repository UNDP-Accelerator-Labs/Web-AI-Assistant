"""
This part of the script initiates the global chat interface 
that the user will interact with. 

It takes a conversation input, and can be passed any Ollama operable model.
"""

# from ollama import chat
# from ollama import ChatResponse

from colorama import Fore # this is to colorize the terminal output

from sys import path as syspath
from os.path import join, dirname

syspath.append(join(dirname(__file__), "../../"))
from utils import chat

def assistant_response (**kwargs):
  conversation = kwargs.get("conversation", None)
  stream_output = kwargs.get("stream_output", False)
  kwargs.pop("conversation")

  if conversation is None:
    raise Exception("missing conversation")

  if stream_output == True:
    print(Fore.CYAN + 'ASSISTANT:')

  full_response = chat(
    conversation,
    **kwargs
  )

  return full_response
