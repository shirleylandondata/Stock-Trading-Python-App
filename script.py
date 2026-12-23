import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("POLYGON_API_KEY")

print('Hello world')
print('Key loaded:', API_KEY is not None)