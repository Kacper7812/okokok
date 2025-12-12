import tv

def main():
   # object creation
   telewzior = tv.TV()
   print(telewzior.show_status())
   telewzior.turn_on()
   print(telewzior.show_status())
   telewzior.turn_off()
   print(telewzior.show_status())
   

   # object usage
   

if __name__ == "__main__":
   main() 