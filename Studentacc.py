# serious oop with classes and inheritance pthon practice 

import json
import os
import logging
import random
import Studentmain as main

class Acc:
  def __init__(self):
    pass
    
  def openfi(self):
    with open("auth_data.json", "r") as file:
      self.d= json.load(file)
    
  def conf_pwun (self):
    self.openfi()
    
    while True:
      
      print (f'''------- UserName requirements -------
      
      1. Must include uppercase 
      
      2. Must be 8 character or more
      
      3. can include number or special characters optional
      ''')
      
      self.username = input("Enter user_name or x to quit: ")
        
      fl = list(filter (lambda x: x["username"] == self.username, self.d))
      
      if fl:
        print("username already exist! try again.")
        
      else:
        if self.username == "x".lower():
          break
          
        self.username_requirements = [
          any(char.isupper() or char.isdigit() or not char.isalnum() for char in self.username),
          8 <= len(self.username)
        ]
        
        if all(self.username_requirements): 
          print(f"username {self.username} successful..")
          break
        else:
          print("invalid check username requirements..")
        
    while True:
      
      print (f'''------- Password requirements -------
      
      1. Must include uppercase 
      
      2. Must be 8 character or more
      
      3. must include number and special characters
      
      ''')
      
      self.password = input("Enter password or x to quit: ")
      
      if self.password== "x".lower():
        break 
      self.psw_requirements = (
        any(char.isupper() for char in self.password),
        8 <= len(self.password),
        any(not char.isalnum() for char in self.password),
        any(char.isdigit() for char in self.password)
      )
      
      if all(self.psw_requirements):
        print(f"password {"-" * len(self.password)} successful..\n")
        break
       
      else:
        print("invalid check password requirements..\n")
    while True:
      print ("---------- Leave blank if no email ----------\n")
      self.email = input("Enter email if you have: ").lower()
      
      email_req = [9 <= len(self.email) ,
      any(char.isdigit() or char == "@" for char in self.email ),
      self.email[-4: ] == ".com" or ".co",
      ]
      
      if self.email:
        if all(email_req):
          print("registered successfully 👤\n")
          break
        else:
          print("\n Invalid Please enter a valid email!!\n")
          continue
        
      elif not self.email:
        print("registered successfully \n")
        break

class Det_sec(Acc):
  def __init__(self):
    pass
   
  def det_acc(self):
    while True:
      try:
        nig = False
        while nig == False:
          self.full_name = input ("Enter student full name: ")
          self.bd = input("\nEnter Date of Birth: ")
          self.cur_lev = int(input("\nEnter current level: "))
          self.par_num = input("\nEnter parent No: ")
          self.stu_num = input("\nEnter number if available: ")
          self.classrank = input("\nEnter Class Rank (A, B, C...): ").upper()
          print ()
          
          self.add_det = {
              "fullname": self.full_name,
              "dob": self.bd,
              "level": self.cur_lev,
              "parentno": self.par_num,
              "studentno": self.stu_num,
              "Rank": self.classrank
            }
          
          if not any(self.add_det.values()):
            print("------ Must fill in details 👇 ------\n")
            
          else:
            nig = True
        break
      except Exception as e:
        print("__________________________________________")
        print(e)
        print("Enter a number in the Level field! \n")

class Main_signup(Det_sec):
  def __init__(self):
    self.jsn = "auth_data.json"
    
    super().__init__()
    
    if os.path.exists(self.jsn):
      pass
     
    else:
      self.json_init()
      
    self.json_dta()
    
  def json_init(self):
    
    with open(self.jsn, "w") as file:
      json.dump([], file)
      
  def json_dta (self):
    
    self.conf_pwun()
    
    if self.password == "x".lower() or self.username == "x".lower():
      pass
      
    else:
      
      jsdata = {
        "username": self.username,
        "email": self.email,
        "password": self.password
      }
      
      with open (self.jsn, "r") as f:
        self.cont = json.load(f)
        self.cont.append(jsdata)
        
      with open (self.jsn, "w") as f:
        json.dump(self.cont, f, indent=4)

class Profile(Main_signup):
  def __init__(self):
    
    self.strr = "profile_data.json"
    
    if os.path.exists(self.strr):
      pass
    else:
      self.json_initp()
      
    self.det_acc()
    super().__init__()
    self.json_dtap()
    
  def json_initp(self):
    
    with open(self.strr, "w") as file:
      json.dump([], file)
      
  def json_dtap (self):
    
    if self.username == "x".lower() or self.password == "x".lower():
      pass
    
    else:
      data = {self.username: self.add_det}
      jsdata = {"username": data}
      
      with open (self.strr, "r") as f:
        conts = json.load(f)
        conts.append(jsdata)
        
      with open (self.strr, "w") as f:
        json.dump(conts, f, indent=4)

class Login():
  def __init__(self):
    
    self.login_mn()
    
  def login_mn(self):
    
    self.logger = logging.getLogger("err")
    logging.basicConfig()
    log_file = logging.FileHandler("log_data.log")
    log_file.setLevel(logging.ERROR)
    
    self.logger.addHandler(log_file)
    
    while True:
      try:
        print("-------- Login <Enter x in any field to quit login>---------\n")
        print("Enter ? in password entry if forgotten password ⁉️_____\n")
        
        self.user_in = input("Enter username or email: ")
        if self.user_in == "x".lower():
          break
        else:
          self.password = input("Enter password or x to quit: ")
          if self.password == "x".lower():
            break
            
          elif self.password == "?":
            self.uppsw()
            
          with open("auth_data.json", "r") as f:
            self.cot = json.load(f)
            
          if self.password == "?":
            pass
          else:
            
            fopt = filter(lambda x: self.user_in == x["username"] or x["email"] and self.password == x["password"], self.cot)
            
            match = list(fopt)
            
            print(match)
          
            if match:
              r = main.Home(match[0]["username"], self.logger, match[0]["email"] )
              r.homemn()
              
            else:
              print ("Invalid Username or password")
            
      except Exception as e:
        print(f"Error! {e}")
        self.logger.error(e, exc_info=True)
        break
       
  def uppsw(self):
    try:
      code = random.randint(1000000, 100000000)
      
      while True:
        print("\n-------| (-1) to resend new code, enter (0) to exit |------- \n")
        
        print("    ", code)
        conf_code = int(input("Enter Code: "))
        
        if conf_code == code:
          while True:
            print ("\n------- Change Password --------\n")
            
            print("---| Please follow password requirements..🙂 |---\n")
            
            new_pword = input("Enter new Password or x to quit: ")
            print()
            
            nwpsw_requirements = (
              any(char.isupper() for char in new_pword),
              8 <= len(new_pword),
              any(not char.isalnum() for char in new_pword),
              any(char.isdigit() for char in new_pword)
            )
             
            if new_pword == "x".lower():
              return
              
            if all(nwpsw_requirements):
              with open("auth_data.json", "r") as f:
                cot = json.load(f)
              check = list(filter(lambda x: x["username"] == self.user_in, cot))
              
              if check:
                check[0]["password"] = new_pword
                
                with open("auth_data.json", "w") as f:
                  json.dump(cot, f, indent = 4)
                  
                print(f"password change {"-" * len(new_pword)} successful..\nLogin with New Password!\n")
                return
                  
              else:
                print ("unexisting user! 👤🔐")
             
            else:
              print("invalid check password requirements..\n")
              
        elif conf_code == -1:
          code = (random.randint(1000000, 100000000))
          print(f"New code {code}")
          
        elif conf_code == 0:
          return
         
        else:
          print("Incorrect Code entry!.. \nTry again...!")
          
    except Exception as e:
      print(e)
      self.logger.error(f"Recorded {e}")

class Home():
  def __init__(self):
    
    while True:
      print (f'''{"_" * 40}
      Miracle DC School \n{"_" * 40}
      
      1. Create Account
      
      2. Login
      
      3. Exit
      ''')
      
      sel = input("Entry: ")
      
      if sel == "1":
        snup = Profile()
        
        if snup.username or snup.password == "x".lower():
          pass
        else:
          Login()
        
      elif sel == "2":
        login = Login()
        
      elif sel == "3":
        break
       
      else:
        print("Invalid input")
      
ss = Home()