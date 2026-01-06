# -*- coding: utf-8 -*-
"""
Created on Sat Dec 13 18:25:44 2025

@author: Earl
"""

# -*- coding: utf-8 -*-
"""
Created on Sun Nov 16 20:36:34 2025

@author: Earl
"""
#printing menu
items = {1: ('Nova', 3.50), #this is a tuple within a dictionary 
         2: ('Piattos', 3.50), #it has a key in this case (2) and a name (piattos) and a price (3.50)
         3: ('Martis', 3.00),
         4: ('Tortillios', 4.00),
         5: ('Roller Coaster', 3.00),
         6: ('Snickers', 5.00),
         7: ('Sour Patch Kids', 7.00),
         8: ('M&M', 5.00),
         9: ('Combos', 4.00),
         10: ('Cheetos', 7.00)
         }

drinks = {11: ('Water', 1.00),
         12: ('Coke', 5.00),
         13: ('Sprite', 5.00),
         14: ('Apple Juice', 3.50),
         15: ('Orange Juice', 3.00),
         16: ('Fiji Water', 10.50),
         17: ('Gatorade', 7.50),
         18: ('C2 Red', 5.00),
         19: ('C2 Green', 5.00),
         20: ('C2 Yellow', 5.00)
         }
    
print ("\n\nMENU")
print("\nSnacks:")
for key,(name,price) in items.items(): #this is a for loop that will get the key,name and price
    print(f"{key}. {name} - Price = {price}")#and this will print those three
print("\nDrinks:")
for key,(name,price) in drinks.items():
    print(f"{key}. {name} - Price = {price}")

#text to speech    
import pyttsx3

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice',voices[1].id)

def bugs(audio):
    engine.say(audio)
    engine.runAndWait()
    
bugs("enter a corresponding number in the list to select an item: ")
    
#selecting in menu
def sel():
    for i in range(5):
        try:
            a = int(input("\nenter a corresponding number in the list to select an item: "))
        except ValueError:
            print("Item not on Menu\nTry again")
            continue

        if a in items:
            return items[a]
            
        elif a in drinks:
            return drinks[a]
        else:
            print("invalid number try again")

    print("Too many failed attempts. Program terminated.")
    return None
            

name, price = sel()
print (f"you selected\n({name})")
print (f"price: {price}")

#money input
print()
try:
    print ("INSERT MONEY HERE")
    b = float(input("balance: "))
except ValueError:
    print ("Invalid amount \nTry again")
else: 
    if b <= price:
        print ("insuffecient amount")
    if b == str:
        print("Invalid")
    else:
        print (f"inserted money:  {b}")

    #dispensing
    import time
    
    if b >= price:
        for i in range (5, 0, -1):
            print(f"\rDispensing {name} in: {i} ", end="\n")
            time.sleep(1)
            
    
        print (f"\nitem dispensed: {name}")
    #change
    change = b - price
    
    if change >= 0 :
        print (f"change: {change}")
        print ("Thankyou")
        
bugs("thankyou come again")
    