from sys import path as syspath
from os.path import join, dirname

from fastapi import FastAPI
import json

syspath.append(join(dirname(__file__), ".."))
from websearch import *
from preferences import *

app = FastAPI()

@app.get("/")
def read_root():
  return { "Hello": "World" }

@app.get("/search")
def search(s: str | None=None, system_prompt: str | None=None, recommendations: bool=False, source_category: str | None=None, n_queries:int=1):
  if system_prompt is None:
    system_prompt = get_system_prompt("neutral")

  conversation = [
    { 
      'role': 'system',
      'content': system_prompt,
    },
  ]

  conversation = run_web_search(
    s, 
    conversation, 
    n_queries=n_queries,
    recommendations=recommendations, 
    model="gemma3:latest", 
    stream_output=False, 
    under_the_hood=True
  )

  response = conversation[-1]["content"]
  return { "prompt": s, "response": response }