# Project 4 — Word Counter
# Author: Muhammed Emin Kalkan

#kullanıcıdan cümleyi alıyoruz

import string

sentence = input("Enter a sentence: ")


# Convert to lowercase and split into a list of words.
# Cümleyi küçük harfe çevirip kelimelerden oluşan bir listeye bölüyoruz.

words = sentence.lower().split()


#len() fonksiyonu, bir listenin içinde kaç eleman olduğunu sayar.
# Count total words using len()

total_words = len(words)
# Hint: sentence.replace(" ", "") removes all spaces
# Hocanın ipucu: sentence.replace(" ", "") cümlesi, metindeki tüm boşlukları 
# hiçlik (empty string) ile değiştirir, yani boşlukları siler.
# Ardından kalan bu bitişik metnin uzunluğunu len() ile ölçeriz.

chars_no_spaces = len(sentence.replace(" ", ""))

# Kelime frekansı sözlüğünü (Dictionary) oluşturma
frequency = {} # Boş bir sözlük oluşturd

 
for word in words:
    # Kelimenin sağındaki ve solundaki tüm noktalama işaretlerini (.strip) soyup atıyoruz
    clean_word = word.strip(string.punctuation)
    
    # Kelime tamamen noktalamadan ibaretse (örneğin sadece "," ise) onu atla
    if clean_word == "":
        continue 
    # EN: Check if the word is in the dictionary.
    # TR: Kelimenin sözlükte olup olmadığını kontrol ediyoruz.
        
    if clean_word in frequency:
        # EN: If yes, increase the count by 1.
        # TR: Eğer kelime sözlükte varsa, sayısını 1 artırıyoruz.
        frequency[clean_word] = frequency[clean_word] + 1
    else:
        # EN: If no, add it to the dictionary and set count to 1.
        # TR: Eğer sözlükte yoksa, kelimeyi ekleyip sayısını 1 olarak belirliyoruz.
        frequency[clean_word] = 1

print(f"Total words: {total_words}")
print(f"Total characters (no spaces): {chars_no_spaces}")
print("Word frequency:")

# EN: Sort the word frequency output from most to least common.
# TR: Kelime frekansını, sayılarına göre en çoktan en aza doğru sıralıyoruz.
sorted_frequency = sorted(frequency.items(), key=lambda item: item[1], reverse=True)


# Bir sözlüğün içindeki hem Anahtarı (word) hem de Değeri (count) 
# aynı anda çekmek için .items() metodunu kullanırız.
for word, count in frequency.items():
    print(f"  {word}  -> {count}")        