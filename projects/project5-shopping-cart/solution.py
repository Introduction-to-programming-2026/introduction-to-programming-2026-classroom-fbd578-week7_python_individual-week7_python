# Project 5 — Shopping Cart
# Author: Muhammed Emin Kalkan

# EN: Define the menu using a dictionary where the key is the number and the value is a tuple (name, price).
# TR: Menüyü anahtarın numara değerin ise (isim, fiyat) ikilisi olduğu bir sözlük ile tanımlıyoruz


menu = {
  1: ("Apple", 0.50),
  2: ("Banana", 0.30),
  3: ("Milk", 1.20),
  4: ("Bread", 2.00),

}

cart = {}     # { item_name: miktar }
total = 0.0    # Toplam ödenecek tutar

print("--- Shop Menu ---")
# EN: Loop through the menu items using .items().
#.items() ile sözlükteki tüm ürünleri tek tek geziyoruz
for number, (name,price) in menu.items():
# :<10 ismi sola yaslar, .2f ise fiyatı her zaman 2 basamaklı ($0.50 gibi) yapar
    print(f"{number}. {name:<10} ${price:.2f}")

print("5. Done")

#shopping loop (Alışveriş döngüsü)

while True:
    #kullanıcan ürün nunmarası alıyoruz
    choice = int(input("\nChoose an item (1-5): "))

    if choice == 5: # Alışverişi bitir
       break
    
    # EN: Check if the choice exists in the menu.
    if choice in menu: 
# Menüden ürün bilgilerini çekelim
        item_name = menu[choice][0]   #menüden ürün ismini çek
        item_price = menu[choice][1]  #menüden ürün fiyatını çek
        
# Hoca bonus kısmında "Kaç tane eklemek istersin?" diye sorulmasını istemiş
        qty = int(input(f"How many {item_name} would you like ?"))

# Sepeti güncelle (Eğer varsa artır, yoksa 1 yap)

    # Eğer ürün zaten sepette varsa, eski miktarın üzerine ekle
        if item_name in cart:
            cart[item_name] = cart[item_name] + qty 
    ## Eğer ürün ilk kez ekleniyorsa, miktarı direkt ata
        else:
            cart[item_name] = qty

# Toplam tutarı (Birim Fiyat * Miktar) şeklinde güncelle

        total = total + (item_price * qty)
        print(f"added {qty} {item_name}. Total : ${total:.2f}")

              
              
    else:
        print("Invalid chocice. Please try again.")


# Hoca bonus kısmında "$5.00 üzeri alışverişe %10 indirim" istemiş

if total > 5.00:
    discount = total * 0.10 # İndirim tutarı
    total = total - discount # İndirim sonrası toplam
    print(f"\n--- Special Offer: 10% Discount Applied! ---")



# 3. Fişi Yazdır (Receipt)

print("\n--- Receipt ---")

# Sepetteki her bir ürünü ve miktarını yazdırıyoruz
# EN: Loop through each item and its quantity in the cart  
for item_name, qty in cart.items():

# Burada ürünün birim fiyatını tekrar bulmamız gerekebilir veya 
    # sadece miktar yazdırabiliriz
    unit_price = 0 
    for num, (name, price) in menu.items():
        if name == item_name:
            unit_price = price

    # O ürünün satır toplamını hesapla (Miktar * Fiyat)
    line_total = qty * unit_price 
    

    print(f"{item_name:<10} x{qty:<3} ${line_total:.2f}")
#:.2f yapısı hocanın notlarında "2 decimal places" (2 ondalık basamak) uyarısı için özellikle vurgulanmıştı
#  Print the final formatted total (2 decimal places).
# 2 ondalık basamaklı final toplamını yazdırıyoruz
print("-" * 21) #çizgi çekelim
print(f"Total: ${total:.2f}")
print("Thank you!")

