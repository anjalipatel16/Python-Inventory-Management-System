class Product:
    """Represent a product with its details and stock information."""

    def __init__(self,pro_id,category,name,price,quantity):
        """Initialize a product with its attributes."""
  
        self.pro_id=pro_id
        self.name=name
        self.price=price
        self.quantity=quantity
        self.category=category
    def display_product(self):
        """Display the details of a product.""" 
        print("-------Product------")
        print("Product_id:",self.pro_id)   
        print("Product_Category:",self.category)
        print("Product_Name:",self.name)    
        print("Product_Price:",self.price)    
        print("Product_Quantity:",self.quantity)
