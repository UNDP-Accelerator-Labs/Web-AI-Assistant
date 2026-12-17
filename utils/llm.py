"""
This is a helper function that comes on top of the ollama.generate interface to handle the streaming output.
"""
from sys import argv
from colorama import Fore # this is to colorize the terminal output
from ollama import generate as ollama_generate, chat as ollama_chat, embeddings, ChatResponse
from os import environ

# from sentence_transformers import SentenceTransformer

def generate(prompt,**kwargs) -> dict:
  stream_output = kwargs.get('stream_output', False)
  model = kwargs.get('model', environ["MODEL"])
  options = kwargs.get('options', {
    'seed': 42,
    'temperature': 0.2,
    'num_ctx': 4000,
  })
  output_format = kwargs.get("output_format", None)

  stream = ollama_generate(
    prompt=prompt,
    model=model, 
    options=options,
    format=output_format,
    stream=stream_output,
  )

  full_response = ''

  if stream_output == True:
    for chunk in stream:
      print(Fore.CYAN + chunk['response'], end='', flush=True)
      full_response += chunk['response']
    print('\n')
  else:
    full_response = stream['response']

  return full_response

def chat(conversation,**kwargs) -> dict:
  stream_output = kwargs.get('stream_output', False)
  model = kwargs.get('model', environ["MODEL"])
  options = kwargs.get('options', {
    'seed': 42,
    'temperature': 0,
    'num_ctx': 4000,
  })
  output_format = kwargs.get("output_format", None)

  stream: ChatResponse = ollama_chat(
    messages=conversation,
    model=model, 
    options=options,
    format=output_format,
    stream=stream_output,
  )

  full_response = ''

  if stream_output == True:
    for chunk in stream:
      print(Fore.CYAN + chunk['message']['content'], end='', flush=True)
      full_response += chunk['message']['content']
    print('\n')
  else:
    full_response = stream['message']['content']

  return full_response

def embed (doc,**kwargs):
  model = kwargs.get('model', environ["EMBED_MODEL"])

  if not doc:
    raise Exception('missing doc')

  response = embeddings(
    # model='nomic-embed-text',
    model=model,
    prompt=doc.strip()
  )
  """
  Nomic embeddings info: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
  The number of dimensions for Nomic v.15 is 768.
  The number of dimensions for Llama3.1:8B is 4096.
  """
  embedding = response['embedding']
  return embedding

# def embed_single(doc,**kwargs):
#   model = SentenceTransformer("all-MiniLM-L6-v2")
#   vector = model.encode(
#     doc,
#     show_progress_bar=True,
#   )
#   return vector

# def embed_multi(docs,**kwargs):
#   if not isinstance(docs, list):
#     docs = [docs]
#   model = SentenceTransformer("all-MiniLM-L6-v2")
#   vectors = model.encode(
#     docs,
#     show_progress_bar=True,
#   )
#   return vectors

if __name__ == '__main__':
  if len(argv) > 1:
    generate(argv[1], stream_output=True)
  else:
    print('Please add a prompt when calling this module.')