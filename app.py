import os
from dotenv import load_dotenv

load_dotenv()

role = os.getenv("MY_ROLE")

print(f"welcome, praveen! current role: {role}")