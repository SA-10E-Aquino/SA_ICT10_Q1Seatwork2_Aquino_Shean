from pyscript import display

# --------------------
# Variable Declarations
# --------------------


# String data type - restaurant name and owner
restaurant_name = "Sheanarap Foods Restaurant"
owner_name = "Shean Aquino"

# Integer data type - year established
year_established = 2025

# Float data type - popular item price
popular_item_price = 250.00

# Boolean data type - delivery availability
has_delivery = True

# List data type - product names
product_names = ["Adobo", "Pancit Canton", "Lechon (200 grams per Order)", "Sinigang", "Kare-Kare", "Kaldareta", "Afritada", "Menudo", "Halo-Halo", "Leche Flan", "Bibingka", "Puto (5 pieces)", 
"Pinakbet", "Shanghai Roll (5 pieces)", "Palabok", "Gising-gising", "Sinigang na Baboy", "Sinigang na ulo ng Salmon", "Grilled Tuna", "Ginataang Santol (Sinantolan)", "Tortang Talong", "Ginataang Laing"
"Ginataang Kalabasa at Silaw", "Pancake (2 piece)", "Cinnamon Roll", "Carbonara", "Spaghetti", "Cake (Apple Cake, Mango Cake, Strawberry Cake, Chocolate Cake, Vanilla Cake, Cookies & Cream Cake; P.S. Per slice)", 
"Pie (Apple Pie, Egg Pie, Buko Pie; P.S. Per slice)", "White Rice (per cup)", "Yongchao Rice (per cup)", "Garlic Rice (per cup)", "Bacon with Sandwich", "Ham with Sandwich", "Tinapa with Rice (3 pieces)", "Longganisa with Egg", "Tapsilog with Egg",
"Pork Tocino with Egg", "Daing na Bangus with Egg", "Chicken with Egg", "Pork Chop with Egg", "Fried Dilis","Fried Pusit", "Adobong Pusit", "Inihaw na Pusit (per gram)", "Halabos na Hipon", "Bulalo", "Crispy Pata", "Salad", "Buko Pandan (Samalamig)"]
beverages = ["Bottled Water", "Iced Tea", "Mango Smoothie" "Watermelon Shake", "Sago at Gulaman", "Apple Juice", "Orange Juice", "Melon Juice", "Strawberry Juice",
"Red Wine", "Soda (Coca Cola, Coke, Mountain Dew, Pepsi, 7UP, Mirinda, Sprite, Royal, RC, Root Beer)", 
"Brewed Coffee", "Hot Chocolate", "Lemonnade", "Milk Tea", "San Miguel Light Bucket (5 pieces)", "Red Horse (1 per bottle)", "Beer Bucket (5 pieces)",
"Alfonso (1 per bottle)", "Fundador (1 per bottle)",
"Johnnie Walker (1 per bottle)", "Tequila (1 per bottle)",
"Chivas Regal (1 per bottle)", "Tanduay (1 per bottle)" ]

# Tuple data type - business hours
business_hours = ("9:00 AM", "10:00 PM")

# Dictionary data type - menu prices
menu_prices = {
    "Adobo": 250.00,
    "Pancit Canton": 145.00,
    "Lechon (200 grams per Order)": 250.00,
    "Sinigang": 250.00,
    "Kare-Kare": 380.00,
    "Kaldareta": 330.00,
    "Afritada": 250.00,
    "Menudo": 280.00,
    "Halo-Halo": 99.00,
    "Leche Flan": 60.00,
    "Bibingka": 50.00,
    "Puto (5 pieces)": 90.00,
    "Pinakbet": 120.00,
    "Shanghai Roll (5 pieces)": 110.00,
    "Palabok": 95.00,
    "Gising-gising": 180.00,
    "Sinigang na Baboy": 270.00,
    "Sinigang na ulo ng Salmon": 350.00,
    "Grilled Tuna": 350.00,
    "Ginataang Santol (Sinantolan)": 90.00,
    "Tortang Talong": 100.00,
    "Ginataang Laing": 100.00,
    "Ginataang Kalabasa at Silaw": 150.00,
    "Pancake (2 piece)": 170.00,
    "Cinnamon Roll": 90.00,
    "Carbonara": 160.00,
    "Spaghetti": 160.00,
    "Cake (Apple Cake, Mango Cake, Strawberry Cake, Chocolate Cake, Vanilla Cake, Cookies & Cream Cake; P.S. Per slice)": 125.00,
    "Pie (Apple Pie, Egg Pie, Buko Pie; P.S. Per slice)": 90.00,
    "White Rice (per cup)": 20.00,
    "Yongchao Rice (per cup)": 60.00,
    "Garlic Rice (per cup)": 30.00,
    "Bacon with Sandwich": 220.00,
    "Ham with Sandwich": 220.00,
    "Tinapa with Rice (3 pieces)": 135.00,
    "Longganisa with Egg": 150.00,
    "Tapsilog with Egg": 150.00,
    "Pork Tocino with Egg": 150.00,
    "Daing na Bangus with Egg": 150.00,
    "Chicken with Egg": 180.00,
    "Pork Chop with Egg": 180.00,
    "Fried Dilis": 100.00,
    "Fried Pusit": 250.00,
    "Adobong Pusit": 250.00,
    "Inihaw na Pusit (per gram)": 380.00,
    "Halabos na Hipon": 380.00,
    "Bulalo": 400.00,
    "Crispy Pata": 550.00,
    "Salad": 230.00,
    "Buko Pandan (Samalamig)": 130.00,
    "Bottled Water": 40.00,
    "Iced Tea": 80.00,
    "Mango Smoothie": 160.00,
    "Watermelon Shake": 160.00,
    "Sago at Gulaman": 100.00,
    "Apple Juice": 160.00,
    "Orange Juice": 160.00,
    "Melon Juice": 160.00,
    "Strawberry Juice": 180.00,
    "Red Wine": 380.00,
    "Soda (Coca Cola, Coke, Mountain Dew, Pepsi, 7UP, Mirinda, Sprite, Royal, RC, Root Beer)": 90.00,
    "Brewed Coffee": 85.00,
    "Hot Chocolate": 90.00,
    "Lemonnade": 75.00,
    "Milk Tea": 110.00,
    "San Miguel Light Bucket (5 pieces)": 450.00,
    "Red Horse (1 per bottle)": 100.00,
    "Beer Bucket (5 pieces)": 450.00,
    "Alfonso (1 per bottle)": 160.00,
    "Fundador (1 per bottle)": 850.00,
    "Johnnie Walker (1 per bottle)": 1400.00,
    "Tequila (1 per bottle)": 800.00,
    "Chivas Regal (1 per bottle)": 2500.00,
    "Tanduay (1 per bottle)": 350.00,
}

# Set data type - common allergens
common_allergens = {"Peanuts", "Soy", "Shellfish", "Gluten", "Dairy", "Eggs", "Milk", "Wheat", "Tree Nuts", "Fish", "Crustaceans", "Mollusks", "Sesame", "Alcohol"}

# Join with separators
allergen_list = " | ".join(sorted(common_allergens))

# Float data type - tax rate
tax_rate = 0.08  # 8% tax

# --------------------
# Displaying Data on Webpage
# --------------------

# Displaying restaurant information
display(restaurant_name, target="restaurantName")
display(f"Owner: {owner_name}", target="ownerName")
display(f"Since {year_established}", target="yearEstablished")

# Display menu items
display("Adobo", target="prod1")
display(f"₱{menu_prices['Adobo']:.2f}", target="price1")

display("Pancit Canton", target="prod2")
display(f"₱{menu_prices['Pancit Canton']:.2f}", target="price2")

display("Lechon (200 grams per Order)", target="prod3")
display(f"₱{menu_prices['Lechon (200 grams per Order)']:.2f}", target="price3")

display("Sinigang", target="prod4")
display(f"₱{menu_prices['Sinigang']:.2f}", target="price4")

display("Kare-Kare", target="prod5")
display(f"₱{menu_prices['Kare-Kare']:.2f}", target="price5")

display("Kaldareta", target="prod6")
display(f"₱{menu_prices['Kaldareta']:.2f}", target="price6")

display("Afritada", target="prod7")
display(f"₱{menu_prices['Afritada']:.2f}", target="price7")

display("Menudo", target="prod8")
display(f"₱{menu_prices['Menudo']:.2f}", target="price8")

display("Halo-Halo", target="prod9")
display(f"₱{menu_prices['Halo-Halo']:.2f}", target="price9")

display("Leche Flan", target="prod10")
display(f"₱{menu_prices['Leche Flan']:.2f}", target="price10")

display("Bibingka", target="prod11")
display(f"₱{menu_prices['Bibingka']:.2f}", target="price11")

display("Puto (5 pieces)", target="prod12")
display(f"₱{menu_prices['Puto (5 pieces)']:.2f}", target="price12")

display("Pinakbet", target="prod13")
display(f"₱{menu_prices['Pinakbet']:.2f}", target="price13")

display("Shanghai Roll (5 pieces)", target="prod14")
display(f"₱{menu_prices['Shanghai Roll (5 pieces)']:.2f}", target="price14")

display("Palabok", target="prod15")
display(f"₱{menu_prices['Palabok']:.2f}", target="price15")

display("Gising-gising", target="prod16")
display(f"₱{menu_prices['Gising-gising']:.2f}", target="price16")

display("Sinigang na Baboy", target="prod17")
display(f"₱{menu_prices['Sinigang na Baboy']:.2f}", target="price17")

display("Sinigang na ulo ng Salmon", target="prod18")
display(f"₱{menu_prices['Sinigang na ulo ng Salmon']:.2f}", target="price18")

display("Grilled Tuna", target="prod19")
display(f"₱{menu_prices['Grilled Tuna']:.2f}", target="price19")

display("Ginataang Santol (Sinantolan)", target="prod20")
display(f"₱{menu_prices['Ginataang Santol (Sinantolan)']:.2f}", target="price20")

display("Tortang Talong", target="prod21")
display(f"₱{menu_prices['Tortang Talong']:.2f}", target="price21")

display("Ginataang Laing", target="prod22")
display(f"₱{menu_prices['Ginataang Laing']:.2f}", target="price22")

display("Ginataang Kalabasa at Silaw", target="prod23")
display(f"₱{menu_prices['Ginataang Kalabasa at Silaw']:.2f}", target="price23")

display("Pancake (2 piece)", target="prod24")
display(f"₱{menu_prices['Pancake (2 piece)']:.2f}", target="price24")

display("Cinnamon Roll", target="prod25")
display(f"₱{menu_prices['Cinnamon Roll']:.2f}", target="price25")

display("Carbonara", target="prod26")
display(f"₱{menu_prices['Carbonara']:.2f}", target="price26")

display("Spaghetti", target="prod27")
display(f"₱{menu_prices['Spaghetti']:.2f}", target="price27")

display("Cake (Apple Cake, Mango Cake, Strawberry Cake, Chocolate Cake, Vanilla Cake, Cookies & Cream Cake; P.S. Per slice)", target="prod28")
display(f"₱{menu_prices['Cake (Apple Cake, Mango Cake, Strawberry Cake, Chocolate Cake, Vanilla Cake, Cookies & Cream Cake; P.S. Per slice)']:.2f}", target="price28")

display("Pie (Apple Pie, Egg Pie, Buko Pie; P.S. Per slice)", target="prod29")
display(f"₱{menu_prices['Pie (Apple Pie, Egg Pie, Buko Pie; P.S. Per slice)']:.2f}", target="price29")

display("White Rice (per cup)", target="prod30")
display(f"₱{menu_prices['White Rice (per cup)']:.2f}", target="price30")

display("Yongchao Rice (per cup)", target="prod31")
display(f"₱{menu_prices['Yongchao Rice (per cup)']:.2f}", target="price31")

display("Garlic Rice (per cup)", target="prod32")
display(f"₱{menu_prices['Garlic Rice (per cup)']:.2f}", target="price32")

display("Bacon with Sandwich", target="prod33")
display(f"₱{menu_prices['Bacon with Sandwich']:.2f}", target="price33")

display("Ham with Sandwich", target="prod34")
display(f"₱{menu_prices['Ham with Sandwich']:.2f}", target="price34")

display("Tinapa with Rice (3 pieces)", target="prod35")
display(f"₱{menu_prices['Tinapa with Rice (3 pieces)']:.2f}", target="price35")

display("Longganisa with Egg", target="prod36")
display(f"₱{menu_prices['Longganisa with Egg']:.2f}", target="price36")

display("Tapsilog with Egg", target="prod37")
display(f"₱{menu_prices['Tapsilog with Egg']:.2f}", target="price37")

display("Pork Tocino with Egg", target="prod38")
display(f"₱{menu_prices['Pork Tocino with Egg']:.2f}", target="price38")

display("Daing na Bangus with Egg", target="prod39")
display(f"₱{menu_prices['Daing na Bangus with Egg']:.2f}", target="price39")

display("Chicken with Egg", target="prod40")
display(f"₱{menu_prices['Chicken with Egg']:.2f}", target="price40")

display("Pork Chop with Egg", target="prod41")
display(f"₱{menu_prices['Pork Chop with Egg']:.2f}", target="price41")

display("Fried Dilis", target="prod42")
display(f"₱{menu_prices['Fried Dilis']:.2f}", target="price42")

display("Fried Pusit", target="prod43")
display(f"₱{menu_prices['Fried Pusit']:.2f}", target="price43")

display("Adobong Pusit", target="prod44")
display(f"₱{menu_prices['Adobong Pusit']:.2f}", target="price44")

display("Inihaw na Pusit (per gram)", target="prod45")
display(f"₱{menu_prices['Inihaw na Pusit (per gram)']:.2f}", target="price45")

display("Halabos na Hipon", target="prod46")
display(f"₱{menu_prices['Halabos na Hipon']:.2f}", target="price46")

display("Bulalo", target="prod47")
display(f"₱{menu_prices['Bulalo']:.2f}", target="price47")

display("Crispy Pata", target="prod48")
display(f"₱{menu_prices['Crispy Pata']:.2f}", target="price48")

display("Salad", target="prod49")
display(f"₱{menu_prices['Salad']:.2f}", target="price49")

display("Buko Pandan (Samalamig)", target="prod50")
display(f"₱{menu_prices['Buko Pandan (Samalamig)']:.2f}", target="price50")

display("Bottled Water", target="prod51")
display(f"₱{menu_prices['Bottled Water']:.2f}", target="price51")

display("Iced Tea", target="prod52")
display(f"₱{menu_prices['Iced Tea']:.2f}", target="price52")

display("Mango Smoothie", target="prod53")
display(f"₱{menu_prices['Mango Smoothie']:.2f}", target="price53")

display("Watermelon Shake", target="prod54")
display(f"₱{menu_prices['Watermelon Shake']:.2f}", target="price54")

display("Sago at Gulaman", target="prod55")
display(f"₱{menu_prices['Sago at Gulaman']:.2f}", target="price55")

display("Apple Juice", target="prod56")
display(f"₱{menu_prices['Apple Juice']:.2f}", target="price56")

display("Orange Juice", target="prod57")
display(f"₱{menu_prices['Orange Juice']:.2f}", target="price57")

display("Melon Juice", target="prod58")
display(f"₱{menu_prices['Melon Juice']:.2f}", target="price58")

display("Strawberry Juice", target="prod59")
display(f"₱{menu_prices['Strawberry Juice']:.2f}", target="price59")

display("Red Wine", target="prod60")
display(f"₱{menu_prices['Red Wine']:.2f}", target="price60")

display("Soda (Coca Cola, Coke, Mountain Dew, Pepsi, 7UP, Mirinda, Sprite, Royal, RC, Root Beer)", target="prod61")
display(f"₱{menu_prices['Soda (Coca Cola, Coke, Mountain Dew, Pepsi, 7UP, Mirinda, Sprite, Royal, RC, Root Beer)']:.2f}", target="price61")

display("Brewed Coffee", target="prod62")
display(f"₱{menu_prices['Brewed Coffee']:.2f}", target="price62")

display("Hot Chocolate", target="prod63")
display(f"₱{menu_prices['Hot Chocolate']:.2f}", target="price63")

display("Lemonnade", target="prod64")
display(f"₱{menu_prices['Lemonnade']:.2f}", target="price64")

display("Milk Tea", target="prod65")
display(f"₱{menu_prices['Milk Tea']:.2f}", target="price65")

display("San Miguel Light Bucket (5 pieces)", target="prod66")
display(f"₱{menu_prices['San Miguel Light Bucket (5 pieces)']:.2f}", target="price66")

display("Red Horse (1 per bottle)", target="prod67")
display(f"₱{menu_prices['Red Horse (1 per bottle)']:.2f}", target="price67")

display("Beer Bucket (5 pieces)", target="prod68")
display(f"₱{menu_prices['Beer Bucket (5 pieces)']:.2f}", target="price68")

display("Alfonso (1 per bottle)", target="prod69")
display(f"₱{menu_prices['Alfonso (1 per bottle)']:.2f}", target="price69")

display("Fundador (1 per bottle)", target="prod70")
display(f"₱{menu_prices['Fundador (1 per bottle)']:.2f}", target="price70")

display("Johnnie Walker (1 per bottle)", target="prod71")
display(f"₱{menu_prices['Johnnie Walker (1 per bottle)']:.2f}", target="price71")

display("Tequila (1 per bottle)", target="prod72")
display(f"₱{menu_prices['Tequila (1 per bottle)']:.2f}", target="price72")

display("Chivas Regal (1 per bottle)", target="prod73")
display(f"₱{menu_prices['Chivas Regal (1 per bottle)']:.2f}", target="price73")

display("Tanduay (1 per bottle)", target="prod74")
display(f"₱{menu_prices['Tanduay (1 per bottle)']:.2f}", target="price74")

# Business Hours
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")

# Allergens
display(allergen_list, target="allergenList")

# Delivery Info
if has_delivery:
    display("Delivery Available", target="deliveryInfo")
else:
    display("Delivery Not Available", target="deliveryInfo")