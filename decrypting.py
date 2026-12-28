from cryptography.fernet import Fernet
import json 
from pathlib import Path
from helpers import print_error
def content_json_FILE(key_path, file_path, display = True) :
     key_path = Path (key_path)
     if not key_path.exists():
         print_error("the key does not found")
         return None 
     with open (key_path, "rb") as file :
         use_key = file.read()
         key = Fernet(use_key)
         json_path = Path (file_path)
     if not json_path.exists():
         print_error("the json file does not found")
         return None
     all_content = [] 
     with open(json_path, "r") as file:
         encrypted_data = json.load(file)
     for individual_encryption_file in encrypted_data :
         individual_encryption_file = individual_encryption_file.encode()
         content = key.decrypt(individual_encryption_file)
         content = json.loads(content.decode())
         all_content.append(content)
         if display :
             print (content)
     return all_content

