#from datetime 
import datetime
import json
import os

class Tracker:
  def __init__(self):
    self.date_timeMonitor()
      
      
  def date_timeMonitor(self):
    self.date = datetime.datetime.now().strftime('%y / %m / %d')
    
    self.time = datetime.datetime.now().strftime("%H - %M - %S")
    