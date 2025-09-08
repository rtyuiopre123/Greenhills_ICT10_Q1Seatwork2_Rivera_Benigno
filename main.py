# Data
restaurant_name = "67th Avenue"
owner_name = "Benigno Ignacio Rivera"
year_established = 2010
has_delivery = True
business_hours = {"Opening": "6:00 AM", "Closing": "7:00 PM"}
menu_prices = {
    "Beef Tapa": 180.00,
    "Chicken Adobo": 150.00,
    "Pancit Canton": 120.00,
    "Halo-Halo": 95.00,
    "Buko Juice": 50.00
}

from js import document

document.getElementById("restaurant_name").innerHTML = restaurant_name
document.getElementById("owner").innerHTML = f"By {owner_name}"
document.getElementById("year").innerHTML = f"Since {year_established}"
document.getElementById("menu_title").innerHTML = "Menu & Prices"

menu_html = ""
for item, price in menu_prices.items():
    menu_html += f"<tr><td>{item}</td><td>₱{price:.2f}</td></tr>"
document.getElementById("menu_body").innerHTML = menu_html

document.getElementById("hours").innerHTML = (
    f"Open: {business_hours['Opening']} - {business_hours['Closing']}"
)

delivery = document.getElementById("delivery")
delivery.innerHTML = "✅ Delivery Available" if has_delivery else "❌ No Delivery"
