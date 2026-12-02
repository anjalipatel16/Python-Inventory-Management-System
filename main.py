from inventory import Inventory
store = Inventory()

def Menu():
   while True:
      print("1.add_product.\n2.search_product.\n3.delete_product.\n4.update_product.\n5.Low_stock.\n6.Out of Stock.\n7.search_by_name.\n8.Most_expensive_product\n9.sort_by_price.\n10.sort_by_quantity.\n11.cheapest_product.\n12.Sell_product.\n13.Restock_product.\n14.Apply_discount.\n15.Category_wise_product.\n16.View_product_info.\n17.Get_inventory_product.\n18.Exit.")
      choice=input("Enter choice number:")
      if choice=="1":
         store.add_product()
      elif choice=="2":
         store.search_product()
      elif choice=="3":
         store.delete_product()
      elif choice=="4":
         store.update_product()
      elif choice=="5":
         store.low_stock()
      elif choice=="6":
         store.out_stock()
      elif choice=="7":
         store.search_pro_Name()
      elif choice=="8":
         store.most_Expensive_Product()
      elif choice=="9":
         store.sort_by_Price()
      elif choice=="10":
         store.sort_by_Quantity()
      elif choice=="11":
         store.cheapest_Product()
      elif choice=="12":
         store.sell_Product()
      elif choice=="13":
         store.restock_product()
      elif choice=="14":
         store.apply_discount()
      elif choice=="15":
         store.category_wise_product()
      elif choice=="16":
         store.view_product()   
      elif choice=="17":
         store.generate_Inventory_report()
      elif choice=="18":
        print("Thank you!")
        break

      else:
        print("Invalid choice! Please try again.")         

if __name__ == "__main__":
    store.load_product()
    Menu()   