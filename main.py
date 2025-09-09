from pyscript import display


owner_name = "Adrian Gavina" #string
year_established = 2023 #integer
popular_item = "Pasteta" #string
has_delivery = True #boolean
product_names= ['PasteSteak', 'PasteBalls', 'PasteGang'] #list
business_hours = ("8:30 AM", "10:00PM") #tuple
menu_prices = {'PasteSteak':'550PHP', 'PasteBalls':'400PHP', 'Pastegang':'350PHP'} #dictionary
common_allergens = "Eggs" #string
tax_rate = "20%" #string

display(owner_name, target="ownerName" )
display(year_established, target="yearEstablished" )
display(popular_item, target="popularItem" )
display(has_delivery, target="hasDelivery" )
display(product_names, target="productNames" )
display(business_hours, target="businessHours" )
display(menu_prices, target="menuPrices" )
display(common_allergens, target="commonAllergens")
display(tax_rate, target="taxRate" )
