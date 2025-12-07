import requests
from tkinter import *

class GetAPIData:
    def __init__(self, location):
        '''
        Docstring for __init__
        
        :param location: eg.:'Pune' or '48.8567,2.3508'
        '''
        apikey = '0b3f84ef56664c31b7d103145250709'
        self.para = {'key': apikey, 'q': location}
        self.r = requests.get( url="http://api.weatherapi.com/v1/current.json",
                        params=self.para)
        self.data = self.r.json()
    
    def fetch(self):
        return self.data
    



