import json
from cryptography.fernet import Fernet
from pathlib import Path
from helpers import  print_error
def crypting_jsonFILE(key_path, file_path, loaded_json) :
     file_path = Path (file_path)
     key_path = Path(key_path)
     try :
         with open (key_path, "rb") as file :
             key = file.read()
     except Exception as e :
         print(f"erorr with key : {e}")
         return False 
     cipher = Fernet(key)
     encrypted_entries = []
     for entry in loaded_json:
         entry_bytes = json.dumps(entry).encode("utf-8")
         encrypted = cipher.encrypt(entry_bytes)
         encrypted_entries.append(encrypted.decode("utf-8"))
     try :
         with open (file_path, "w") as file :
             json.dump(encrypted_entries, file)
             print ("the changes are saved !\n")
     except Exception as e :
         print_error("changes are not  saved : ")
         print(e)
         return False
     return True 

