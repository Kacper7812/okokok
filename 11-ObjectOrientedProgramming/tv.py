class TV:
    def __init__(self):
      self.is_on = False
    def turn_off(self):
      self.is_on=False

    def turn_on(self):
      self.is_on =True
    def channel_no(self):
       self.channel_no =1
    def channel_no_new(self):
       
       
    def show_status(self):
       if self.is_on==True:
          print(f"Tv is: On, Channel: {self.channel_no()}")
       else:
          print("Tv is: Off")
    