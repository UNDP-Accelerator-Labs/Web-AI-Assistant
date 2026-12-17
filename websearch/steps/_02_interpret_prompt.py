"""
This part of the script derives `n_queries` strings 
to search in the desired search engine.

It takes the user prompt, the broader conversation, 
and the number of query terms to return (defaults to 3) 
as input, and can be passed any Ollama operable model.

*Notes*: the search engine is not called here. This script only 
generates a python list of search queries related to the prompt.

"""

import json
from sys import path as syspath, argv
from os.path import join, dirname

syspath.append(join(dirname(__file__), "../../"))
from utils import chat

def compile_SYS_PROMT (n_queries=3):
  return f"""
  You are not an AI assistant that responds to a users.
  You are an AI web search query generator that returns a list of simple search queries 
  that will then be used to search for content online using an engine like Google Search.
  
  You are given a USER PROMPT and a CONVERSATION for context. 
  The CONVERSATION is provided as a json array of objets.
  From the USER PROMPT and the CONVERSATION, you infer {n_queries} associated search queries 
  that you return as a JSON object with no syntax errors. Use the following structure:

  {{
    "search": ["search query 1", "search query 2", "search query n"]
  }}

  If the USER PROMPT or CONVERSATION contain important entities like dates and locations, 
  include these in all search queries. Aim for diversity of search queries.

  You retrun the JSON object of search queries and nothing else. 
  """

def interpret_prompt (**kwargs):
  prompt = kwargs.get("prompt", None)
  main_conversation = kwargs.get("conversation", [])
  n_queries = kwargs.get("n_queries", 3)
  stream_output = kwargs.get("stream_output", True)
  kwargs.pop("conversation")

  if prompt is None:
    raise Exception("missing prompt")

  if stream_output == True:
    print("[AGENT] SEARCH QUERY GENERATOR:")

  conversation = [
    {
      "role": "system",
      "content": compile_SYS_PROMT(n_queries),
    },
    {
      "role": "user",
      "content": f"""
      CONVERSATION: {main_conversation}
      CREATE A JSON INTERPRETABLE LIST OF SEARCH QUERIES FROM THIS USER PROMPT: {prompt}
      """
    },
  ]
  options = {
    "seed": 42,
    "temperature": 0.5,
    "num_ctx": 10000,
  }

  full_response = chat(
    conversation,
    output_format="json",
    options=options,
    **kwargs
  )

  print(full_response)

  # print(json.loads(full_response.strip()).get("search", []))
  return json.loads(full_response.strip()).get("search", [])[:int(n_queries)]

if __name__ == "__main__":
  if len(argv) < 2:
    print ("missing prompt")
  else:
    prompt = argv[1]
    interpret_prompt(prompt=prompt, stream_output=True)