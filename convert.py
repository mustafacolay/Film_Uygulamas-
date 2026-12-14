from PyQt6 import uic # ui dönüştürücü
with open("FilmUygulamam.py","w",encoding="UTF-8") as dosya: #Burada dosya açma işlemi yapıldı
    uic.compileUi("FilmUygulamam.ui",dosya) #açılan dosyaya ui dosyamdaki kodlar derlenip yeni dosyaya python olarak yazıldı