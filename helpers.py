import string 
import secrets 
import json
more_elements = "!@#$%&*?"
from cryptography.fernet import Fernet
def genarting_password (lenght : int ) :
     chars: str = string.ascii_letters + string.digits + more_elements
     password: str = "".join(secrets.choice(chars) for _ in range (lenght))
     return password
def input_as_JSON (app_name, password, addition_note, json_ID) :
        user_input_asJSON = {
                "ID" : json_ID,
                "app name" : app_name,
                "the password" : password,
                "addition_note" : addition_note 
                }
        return user_input_asJSON
def print_error(message):
     print(f"\033[31mError: {message}\033[0m")
def gave_ID_function(file_path):
     if not file_path.exists() :
         return 1
     with open (file_path) as file :
         json_data = json.load(file)
     i = len(json_data)
     i+=1
     return i
def correction_functionID(json_loaded) :
     for i, element in enumerate(json_loaded, start = 1) :
         element["ID"] = i
         i+=1
     return json_loaded
def made_JSON_asBYTES(data) : 
     json_data = json.dumps(data)
     json_bytes = json_data.encode()
     return json_bytes 
def made_key (key_path) :
     try : 
         key_path.parent.mkdir(parents = True, exist_ok = True)
         key_path.touch(exist_ok = True)
         key = Fernet.generate_key()
         with open(key_path, "wb") as file :
             file.write(key)
     except Exception as e:
            print_error("error ! with key ! \n")
            print(e)
            sys.exit(1)
def great_password_file_txt (path):
     try :
         path.parent.mkdir(parents = True, exist_ok = True)
         with open (path, "w") as file :
             json.dump([], file)
     except Exception as e:
         print_error("could'n ! great the file/data\n")
         print(e)

