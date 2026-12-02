def Get_valid_price():
   """Get a valid integer input from the user."""
   price=input("Enter product price:")  
   try:
      price=float(price)

      if price>0:
       return price
      else:
         return None
   except ValueError:
       return None    


def Get_integer(message):
 """Get a valid integer input from the user."""

 while True:
   try:
      value=int(input(message)) 
      return value  
   except ValueError:
      print("Enter value in integer")  

def Get_Float(message):  
  """Get a valid float input from the user."""
  
  while True:
   try:
      value=float(input(message))

      if value<=0:
         print("Enter a valid number")
         continue
      return value
      
   except ValueError:
      print("Enter value in float")

def Get_quantity(message):
   """Get a valid positive quantity input from the user."""

   while True:
    try:
       value=int(input(message))
       if value<=0 :
          print("Enter a valid qantity")
          continue
       return value
    except ValueError:
       print("input is invalid") 

def get_discount():
    """Get a valid discount percentage between 1 and 100."""
    
    while True:
            dis_pr=Get_Float("Enter discount pr% :")
            if 0< dis_pr <=100:
               return dis_pr
            else:
               print("Discount must be between 1 and 100")
