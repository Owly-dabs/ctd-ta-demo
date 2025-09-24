# Umbrella store

This is a streamlit app to depict a Umbrella vending machine digital interface. Customers will interact with this app to 
1. Select the umbrella they want
2. Indicate if they are any of the following: Senior Citizen (-$5), Student (-$2), Otaku (-$10)
3. View the final price and pay

The app should have 3 pages: 1. Umbrella selection menu, 2. Payment preview 3. Payment success

## Page 1: Umbrella selection menu
* Simple menu featuring 3 umbrellas -- Normal umbrella ($15), Love umbrella ($20) and Totoro umbrella ($50)
* Weather indicator -- Rainy, Sunny or Overcast (randomly select when app opens/reloads)
* Upon clicking on any of the umbrellas, it should lead to the payment preview page

## Page 2: Payment preview
* User selection -- Select if you are a Senior Citizen (-$5) or Student (-$2) or Otaku (-$10). This selection is optional
* Display payment calculation for user -- Price of umbrella + Weather Surcharge (Rainy +50%, Sunny +25%) + Discount based on user = Final price
* Display total price and a pay button

## Page 3: Payment success
* Simple page showing payment success
* 5 second timeout before redirecting to page 1
