import json
import sys
import tracker as tr

class Home:
  def __init__(self, username, logger, email):
    
    self.username = username
    self.logger = logger
    self.email = email
    
  def homemn(self):
    
    while True:
      print(f'''{"_" * 40}    
      Menu  \n{"_" * 40}
      
      1. Dashboard 📋
      
      2. Student Profile 🥷
      
      4. Log-out❕
      
      5. Exit prog 🚪 ''')
      
      cond = input("Entry: ")
      
      match cond:
         
        case "1":
          dash = dashboard(self.username, self.logger, self.email)
          dash.board()
          
        case "2":
          prof = Profile(self.username, self.logger, self.email)
          prof.profile_set()
          
        case "3":
          pass
          
        case "4":
          break
          
        case "5":
          sys.exit()
          

class Profile(Home):
  def __init__(self, username, logger, email):
    
    super().__init__(username, logger, email)
    
  def file_read(self, file):
    with open (file, "r") as f:
      self.profile = json.load(f)
      
  def read(self):
    self.file_read("profile_data.json")
      
    self.search = list(filter(lambda x: list(x["username"].keys())[0] == self.username, self.profile))
      
      
  def profile_set(self):
    try:
      self.read()
      
      if self.search:
        
        while True:
      
          print(f'''{"_" * 40}    
               Profile 🥷\n{"_" * 40}
            
          🥷  {self.username} Student Profile ♂️          
          \n{"_"*130}
          
          •Full Name: {self.search[0]["username"][self.username]["fullname"]}       
          
          •Rank: {self.search[0]["username"][self.username]["Rank"]}
            
          •DOB: {self.search[0]["username"][self.username]["dob"]}        
          
          •Parent No: {self.search[0]["username"][self.username]["parentno"]}
            
          •Level: {self.search[0]["username"][self.username]["level"]}       
          
          •Phone No: {self.search[0]["username"][self.username]["studentno"]}
          
          •Email Address: {self.email}
          \n{"_"*130}
          
          •(#) to edit profile details                
            
          •(q) to go back
          
            ''')
            
          Entry = input("Entry: ")
          
          match Entry:
            case "#":
              self.editprof()
            case "q":
              break
            case _:
              print("Invalid Entry!")
       
      else:
        pass
       
    except FileNotFoundError as e:
      print(f"\n Error! {e}")
      self.logger.error(f"Error: {e}")
      
  def editprof(self):
    
    print ("--------- Edit Profile Details ----------\n")
    
    print (" Don't Mess With your profile details report to a staff before anything..\n Leave Blank any detail you don't want to change.. or edit..\n")
    
    self.full_name = input ("Enter updated student full name: ")
    
    self.bd = input("\nEnter new  Date of Birth: ")
    
    self.cur_lev = input("\nEnter new current level: ")
    
    self.par_num = input("\nEnter new parent No: ")
    
    self.stu_num = input("\nEnter new number if available: ")
    
    self.Rank = input("\nEnter Class Rank A, B, C...: ")
    
    proflist = [
      self.search[0]["username"][self.username]["fullname"], #0 fullname
      self.search[0]["username"][self.username]["Rank"], #1 Rank
      self.search[0]["username"][self.username]["dob"], #2 dob
      self.search[0]["username"][self.username]["parentno"], #3 parentno
      self.search[0]["username"][self.username]["level"], #4 Level
      self.search[0]["username"][self.username]["studentno"] #student no
      ]
      
    self.read()
     
    if self.search:
      self.search[0]["username"][self.username]["fullname"] = self.full_name if self.full_name else proflist[0]
      
      self.search[0]["username"][self.username]["Rank"] = self.Rank if self.Rank else proflist[1]
      
      self.search[0]["username"][self.username]["dob"] = self.bd if self.bd else proflist[2]
      
      self.search[0]["username"][self.username]["parentno"] = self.par_num  if self.par_num else proflist[3]
      
      self.search[0]["username"][self.username]["level"] = self.cur_lev if self.cur_lev else proflist[4]
      
      self.search[0]["username"][self.username]["studentno"] = self.stu_num if self.stu_num else proflist[5]
      
      with open("profile_data.json", "w") as f:
        json.dump(self.profile, f, indent =4)
      
class dashboard(Profile):
  def __init__(self, username, logger, email):
    
    super().__init__(username, logger, email)
    
  def board(self):
    time = tr.Tracker()
    
    try:
      self.read()
      
      if self.search:
        while True:
          
          print(f'''{"_" * 40}    
          Dashboard 📋\n{"_" * 40}
          
          {self.username} 👤  ♂️                        {time.date}  Session
          
          Class: {self.search[0]["username"][self.username]["level"]}{self.search[0]["username"][self.username]["Rank"]}
          \n{"_"*130}
          
          •(p) to  view profile              
          
          •(q) to go back
          
          ''')
          entry = input("Dashboard Entry: ")
          
          match entry:
              case "p":
                self.profile_set()
              case "q":
                break
              case _:
                print("Invalid Entry!")
                
      else:
        pass
      
    except Exception as e:
      self.logger.error(e)
      print(f"Error! {e}")