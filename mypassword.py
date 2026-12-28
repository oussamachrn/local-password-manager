#VERSION 1.2.0
#this version still need more edits is just for learning, and more optimazing, sapareted files next version will contain that, soon 
#!/usr/bin/env python3
import secrets 
import string
from pathlib import Path
import sys 
import json
from cryptography.fernet import Fernet
APP_DIRACTORY = Path.home()/"APP_PSWRD"
APP_FILE = APP_DIRACTORY / "FILE.txt"
APP_KEY = APP_DIRACTORY / "KEY.txt"
#more elements to great password stronge enough 
more_elements = "!@#$%&*?"
#function that generating the passwords
def genarting_password (lenght : int ) :
    chars: str = string.ascii_letters + string.digits + more_elements
    password: str = "".join(secrets.choice(chars) for _ in range (lenght))
    return password
####################################################
def input_as_JSON (app_name, password, addition_note, json_ID) :
    user_input_asJSON = {
            "ID" : json_ID,
            "app name" : app_name,
            "the password" : password,
            "addition_note" : addition_note 
            }
    return user_input_asJSON
##############################################
def print_error(message):
    print(f"\033[31mError: {message}\033[0m")
###############################################
def gave_ID_function(file_path):
    if not file_path.exists() :
        return 1
    with open (file_path) as file :
        json_data = json.load(file)
    i = len(json_data)
    i+=1
    return i
##########################################
def correction_functionID(json_loaded) :
    for i, element in enumerate(json_loaded, start = 1) :
        element["ID"] = i
        i+=1
    return json_loaded
############################################
def made_JSON_asBYTES(data) : 
    json_data = json.dumps(data)
    json_bytes = json_data.encode()
    return json_bytes 
##########################################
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
############################################
def great_password_file_txt (path):
    try :
        path.parent.mkdir(parents = True, exist_ok = True)
        with open (path, "w") as file :
            json.dump([], file)
    except Exception as e:
        print_error("could'n ! great the file/data\n")
        print(e)
###################################################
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
######################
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
#################################################
while True :
# i will do loop that include three cases if no one of them matches the input the loop contuine 
    answer = input("""to generate new password pass '1' \n
to see the password are already exist pass '2'\n
pass '3' for editing existed elements \n 
pass '4' for adding new elements \n
pass '5' for removing an element \n
pass 'exit' for exiting the programm \n
pass : \n""""")
#first condtion for generating the key if it does not found in the keypath, then encryption the data as json data 
    if answer.strip() == '1' :
        try :
            lenght_password = int (input("pass the lenght of the password : "))
        except ValueError :
            print_error("input an integer biger then 0 \n")
            continue
        if lenght_password <= 0 :
            print("the lenght should be bigger than 0 ")
            continue 
        name_app = input("\nEnter the name of the app you want to generate a password for: ")
        addition_note = input("\nadd addition note : ")
        if addition_note.strip() == '' :
            addition_note = "none"
        the_password = genarting_password(lenght_password)
        ID = gave_ID_function(APP_FILE)
        data_asJSON = input_as_JSON(name_app, the_password, addition_note, ID)
        key_path = APP_KEY 
        if not key_path.exists() :
           the_key = made_key(key_path)
        try :
            with open (key_path, "rb") as file :
                use_key = file.read()
        except Exception :
                print_error ("error! with reading the key")
                sys.exit()
        key = Fernet(use_key)
        json_bytes = made_JSON_asBYTES(data_asJSON)
        encryption = key.encrypt(json_bytes)
        print("the password that generated is : ", the_password , "\nencrypted ! \n"
                )
        saved_passwords_file = APP_FILE
        if not saved_passwords_file.exists() :
            great_password_file_txt(saved_passwords_file)
        try :
                with open (saved_passwords_file, "r") as file :
                    Y = json.load(file)
                    Y.append(encryption.decode())
                    with open (saved_passwords_file, "w") as file :
                        json.dump(Y, file)
                    print("saved encrypted data \n")
        except Exception as e :
                print_error("erorr! with saving the encryption data")
                print(e)
        break
#second is to show the password that already exist 
    elif answer.strip() == '2' :
     key_path = APP_KEY
     if not key_path.exists():
         print("the key does not found \n")
         break
     with open(key_path, "rb") as file :
        use_key = file.read()
        key = Fernet(use_key)
     path = APP_FILE
     if not path.exists() :
         print_error("could'n find file/data")
         break
     with open(path, "r") as file:
        encrypted_data = json.load(file)
        for individual_encryption_file in encrypted_data :
            individual_encryption_file = individual_encryption_file.encode()
            content = key.decrypt(individual_encryption_file)
            content = content.decode()
            print (content)
     sys.exit()
#thired condition is for existing the loop 
    elif answer.lower().strip() == '3' :#########################
            json_data = content_json_FILE(APP_KEY,APP_FILE)
            ID_number = int(input("which the element ID you want to edit ? \n"))
            dat_count = 0 
            selected_jsonDATA = None 
            for element in json_data :
                if element["ID"] == ID_number :
                    selected_jsonDATA = element
            if selected_jsonDATA == None :
                print_error("the ID does'n found \n")
                continue
            APP_NAME = input("type the new app name : \n")
            APP_PASSWORD = input ("type the new password : \n")
            ADDITIONAL_INFORMATION = input("type the upditing additional information : \n")
            if  APP_NAME.strip():
                 selected_jsonDATA["app name"] = APP_NAME.strip()
            if APP_PASSWORD.strip() :
                selected_jsonDATA["the password"] = APP_PASSWORD.strip()
            if ADDITIONAL_INFORMATION.strip() :
                selected_jsonDATA["addition_note"] = ADDITIONAL_INFORMATION.strip()
            crypting_jsonFILE(APP_KEY, APP_FILE, json_data)
            break
    elif answer.lower().strip() == '4':
            json_data = content_json_FILE(APP_KEY,APP_FILE, False)
            if json_data == None :
                sys.exit()
            APP_NAME = input("type the new app name : \n")
            APP_PASSWORD = input ("type the new password : \n")
            ADDITIONAL_INFORMATION = input("type the updating additional information : \n")
            new_element = input_as_JSON(APP_NAME,APP_PASSWORD,ADDITIONAL_INFORMATION,999) 
            json_data.append(new_element)
            json_data = correction_functionID(json_data)
            crypting_jsonFILE(APP_KEY,APP_FILE,json_data)
    elif answer.lower().strip() == '5' :
            json_data = content_json_FILE(APP_KEY,APP_FILE, True)
            if json_data == None :
                print ("error \n")
                sys.exit()
            while True :
                try :
                    removed_ID = int (input("chose the ID you want to remove : \n"))
                except ValueError :
                    print_error("we except interger \n")
                    continue
                selected_jsonDATA = None
                for element in json_data :
                    if element["ID"] == removed_ID :
                        selected_jsonDATA = element 
                if selected_jsonDATA == None :
                    print_error("the ID not found \n")
                    continue
                json_data.remove(selected_jsonDATA)
                json_data = correction_functionID(json_data)
                remove_answer_again = input("do you want to remove other element (Y/N)\n")
                if remove_answer_again.lower().strip() not in ('y', "yes"):
                    crypting_jsonFILE(APP_KEY, APP_FILE,json_data)
                    break
            sys.exit()
    elif answer.lower().strip() == "exit" :
        sys.exit()
    else :
        print ("""please : 
        pass '1' for generate a password 
        pass '2' for see already exist passwords
        pass '3' for edit an exist element 
        pass '4' to add one elemet
        pass '5' to remove an element
        pass 'exit' for exist the programm\n""""")
