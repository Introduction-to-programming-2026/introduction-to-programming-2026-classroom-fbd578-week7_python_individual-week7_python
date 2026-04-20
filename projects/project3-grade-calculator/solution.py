#Project 3 — Grade Calculator
#Author: Muhammed Emin Kalkan



#scores = []` yeni bir boş liste oluşturur. Bu listeye daha sonra kullanıcıdan girilen puanlar eklenecektir.

#for i in range(5):` döngüsü 5 kez tekrar eder. `i` değeri 0’dan başlar ve 4’e kadar sayar.
#score = float(input(f"Enter score {i+1}:"))` satırı ekrana `Enter score 1:`, `Enter score 2:` gibi bir mesaj yazdırır.
#Kullanıcının girdiği değeri alır, `float()` ile ondalıklı sayıya çevirir ve `score` değişkenine atar.

#scores.append(score)` ise bu `score` değerini `scores` listesinin sonuna ekler. Böylece döngü her çalıştığında girilen puanlar listeye kaydedilmiş olur.


scores = []

for i in range(5):

    # i+1 is used so the screen displays "Enter score 1" instead of "score 0"
    #ekranda "enter score 0" olmasın diye i+1 yazdık 
    # Notu ondalıklı (float) sayıya çevirmeyi unutmuyoruz!
    score = float(input(f"Enter score {i+1}:"))

    #scores adlı listenin sonuna score değerini ekler
    # Append the entered score to the 'scores' list
    scores.append(score)

    
#sum listedeki sayıların toplamını alır.
#len litedeki eleman sayısını verir.


average = sum(scores) / len(scores)

# Determine the letter grade based on the average
if average >= 90:
    grade ="A"

elif average >= 80:
    grade ="B"

elif average >= 70:
    grade ="C"

elif average >= 60:
    grade ="D"
else: #60ın altındaysa direkt F
    grade ="F"

#Hocanın ipucu: {average:.1f} yazarsan, virgülden sonra sadece 1 hane gösterir (Örn: 86.6)

print(f"Average: {average:.1f}")
print(f"Grade: {grade}")    

print(f"Highest Score: {max(scores)}")
print(f"Lowest Score: {min(scores)}")





