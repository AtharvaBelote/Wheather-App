import geocoder

class CurruntLocation:
    def get_location(self):
        g = geocoder.ip('me')
        text = str(g.latlng[0])+','+str(g.latlng[1])
        return text
    

