from dotenv import load_dotenv
import os

load_dotenv()

MODEL_PATH = os.getenv("MODEL_PATH")
MODEL_VERSION = os.getenv("MODEL_VERSION")