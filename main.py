import os, pprint, time, json
from common import *
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

print("=" * 100)

start_time = time.time()

load_dotenv()

printENV()

print(evalEndTime(start_time))
