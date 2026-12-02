import json
from product import Product
from utils import Get_integer, get_discount,Get_Float, Get_quantity

class Inventory:
   """Manage product inventory and stock operations."""   
   def __init__(self):
      self.products=[]

   def add_product(self):
    "Add a new product to the inventory." 
    pro_id=Get_integer("Enter product Id:")
   
    found=False

    for product in self.products:
       if product.pro_id==pro_id:
          found=True
          print("Product ID already exists")
          break

    if not found:
         category=input("Enter product Category:").strip()
         name=input("Enter product name:").strip()
         if category=="" or name=="":
            print("Enter name and category") 
            return
   
         price=Get_Float("Enter price :")
         quantity=Get_quantity("Enter Quantity :")

         p=Product(pro_id,category,name,price,quantity)
         self.products.append(p)

         print("Product add Successfully")
         self.Save_products()  
              

   def search_product(self):
     """Search for a product using its product ID."""     
     pro_id=Get_integer("Enter id:")
     found=False
     for product in self.products:
        if product.pro_id==(pro_id):
          found=True
          product.display_product()
          break

     if found==False:
      print("Product not found") 

   def delete_product(self):
    """Delete a product from the inventory using its product ID.""" 
    pro_id=Get_integer("Enter product id for delete:")
    found=False
    for product in self.products:
      if product.pro_id==pro_id:
         found=True
         self.products.remove(product)
         print("Product deleted successfully")

         break
    if found==False:
      print("Product not found")

    for product in self.products:
     product.display_product()  
    if not self.products:
        print("Not product yett!!")

   def update_product(self):
    "Update the price and quantity of an existing product." 
    pro_id=Get_integer("Enter product id:")
    found=False
    for product in self.products:
      if product.pro_id==pro_id:
         found=True
         product.price = Get_Float("Enter updated price: ")
         product.quantity = Get_quantity("Enter updated quantity: ")         
         product.display_product()
         self.Save_products()
         print("Update product list successfully")
         break
    if not found:
      print("Product not found")          

   def sell_Product(self):
    "Sell a product and reduce its available stock." 
    found=False
    pro_id=Get_integer("Enter product id:")

    for product in self.products:
      if product.pro_id==pro_id:
         found=True
         qnt=Get_quantity("Enter quantity:")
         if product.quantity>=qnt:
            product.quantity=product.quantity-qnt
            self.Save_products()
            print("Successful sell")
            break      

         else:
            print("Insufficient Stock")  

    if found==False:
       print("Product not Available")      

   def restock_product(self):
      "Increase the stock quantity of an existing product." 
      found=False
      pro_id=Get_integer("Enter product id:")
      for product in self.products:
            if product.pro_id==pro_id:
               found=True
               restock=Get_quantity("Enter product quantity:")
               product.quantity+=restock
               self.Save_products()
               product.display_product()
               print("Restock product successfully")
               break

      if found==False:
            print("Product not found")
              
   def apply_discount(self):
    "Apply a discount to an existing product's price." 
    found=False
    pro_id=Get_integer("Enter product id:")
    for product in self.products:
      if product.pro_id==pro_id:
         found=True
         dis_pr= get_discount()
         diss=product.price*(dis_pr/100)
         product.price=product.price-diss
         self.Save_products()
         print("Disscount Applied successfully")
         product.display_product()
         break
      
    if found==False:
      print("Product not found") 

   def low_stock(self):
    "Display products with low stock quantity."
    found=False
    for product in self.products:

      if product.quantity<=5:
         found=True
         product.display_product()
      
    if found==False:
      print("No Low Stock Products")   

   def out_stock(self):
    "Display products that are out of stock."
    found=False
    for product in self.products:
      if product.quantity==0:
         found=True
         product.display_product()    
    if found==False:
      print("No product are out of stock")        

   def search_pro_Name(self):
    "Search for products using their names."
    found=False
    pro_name=input("Enter product Name:").strip().lower()
    if not pro_name:
     print("Product name cannot be empty")
     return
    for product in self.products:
      if product.name.lower()==pro_name:
         found=True
         product.display_product()
    if found==False:
      print("Product are not available") 

   def sort_by_Price(self):
      "Sort products according to their prices."
      if not self.products:
             print("No products available")
             return
      Sort_pro=sorted(self.products,key=lambda product:product.price)
      
      for product in Sort_pro:
       product.display_product()

   def sort_by_Quantity(self):
      "Sort products according to their quantities."
      if not self.products:
             print("No products available")
             return
      Sort_qt=sorted(self.products,key=lambda product:product.quantity)
      
      for product in Sort_qt:
       product.display_product()

   def total_inventory(self):
    "Calculate the total value of the inventory."
    if not self.products:
         print("No products available")
         return 
    total=0

    for product in self.products:
      total+=product.price*product.quantity
    print("Total_inventory:",total)

    
   
   def most_Expensive_Product(self):
    "Display the product with the highest price."
    if not self.products:
             print("No products available")
             return 
        
    expensive=max(self.products,key=lambda product:product.price)

    expensive.display_product()
    
   def cheapest_Product(self):
    "Display the product with the lowest price."
    if not self.products:
             print("No products available")
             return 
    
    cheapest=min(self.products,key=lambda product:product.price)

    cheapest.display_product()

   def view_product(self):
    "Display all products in the inventory."
    found=False
    for product in self.products:
       found=True 
       product.display_product()
    if found==False:
       print("Product list is Empty")

   def category_wise_product(self):
    "Display products belonging to a specific category."
    found=False
    ctgry=input("Enter product Category :")
    
    for product in self.products:
      if product.category.lower()==ctgry.lower():
         found=True
         product.display_product()
    if found==False:
      print("Category not found")      

   def generate_Inventory_report(self):
      "Generate a summary report of the inventory."
      total_stock=0
      inventory=0
      low_stock=0
      out_stock=0
      total_pro=len(self.products)
      for product in self.products:
         total_stock+=product.quantity
         inventory+=product.price*product.quantity
         if 0< product.quantity<=5:
            low_stock+=1
         if product.quantity==0:
            out_stock+=1
      print("-----------Inventory Report-----------")
      print("Total Products:",total_pro)
      print("Total Stock Quantity:",total_stock)
      print("Total Inventory Value:",inventory)
      print("Low Stock Products:", low_stock)
      print("Out of Stock Products:", out_stock)


   def Save_products(self):
     "Save product data to a JSON file."
     try:
      data=[]
      for product in self.products:
         data.append(product.__dict__)

      with open ("data/Products.json","w") as file:
       json.dump(data,file,indent=4)   

      print("Product saved successfully")
     except OSError as e:
        print("file saving error as",e)

   def load_product(self):
      "Load product data from a JSON file."
   
      try:
            with open("data/Products.json","r") as file:
             data=json.load(file)
             self.products.clear()

             for product in data:
               obj=Product(**product)
               self.products.append(obj)

      except FileNotFoundError:
         print("file does not exist")  

      except json.JSONDecodeError:
         print("Invalid file format")     

      except OSError as e:
         print("file error",e) 
                    