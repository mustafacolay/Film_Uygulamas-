from FilmUygulamam import * 
from PyQt6.QtWidgets import *
import sys
import sqlite3

def hata_mesajı(error):
    mesaj = QMessageBox()
    mesaj.setText(f"Hata Var : {error}")
    mesaj.setWindowTitle("Uyarı")
    mesaj.setStyleSheet("color:red;font-size:30px;font-weight:bold;font-family:Arial")
    mesaj.setGeometry(750,400,300,200)
    mesaj.exec()
def temizle():
    ui.lineEdit_No.clear()
    ui.lineEdit_Ad.clear()
    ui.lineEdit_Yon.clear()
    ui.lineEdit_Yil.clear()
    ui.lineEdit_Puan.clear()
    ui.comboBox_Tur.setCurrentIndex(0)
def stil_yukle():
    ui.label_1.setStyleSheet("font-family:Calibri;font-weight:bold;background-color:#E0E0E0;")
    ui.label_2.setStyleSheet("font-family:Calibri;font-weight:bold;background-color:#E0E0E0;")
    ui.label_3.setStyleSheet("font-family:Calibri;font-weight:bold;background-color:#E0E0E0;")
    ui.label_4.setStyleSheet("font-family:Calibri;font-weight:bold;background-color:#E0E0E0;")
    ui.label_5.setStyleSheet("font-family:Calibri;font-weight:bold;background-color:#E0E0E0;")
    ui.label_6.setStyleSheet("font-family:Calibri;font-weight:bold;background-color:#E0E0E0;")
    ui.label_7.setStyleSheet("font-family:Calibri;font-weight:bold;background-color:#E0E0E0;")
    ui.radioButton_Izlendi.setStyleSheet("QRadioButton::indicator { width: 13px; height: 13px; border-radius: 7px; border: 2px solid gray; background-color: white; } QRadioButton::indicator:checked { background-color: #2E86C1; }")
    ui.radioButton_Izlenmedi.setStyleSheet("QRadioButton::indicator { width: 13px; height: 13px; border-radius: 7px; border: 2px solid gray; background-color: white; } QRadioButton::indicator:checked { background-color: #2E86C1; }")
    



    ui.pushButton_Ekle.setStyleSheet("font-family:Calibri;font-weight:bold;background-color:#42f557;border-style:outset;border-radius:20px;border-width:5px;border-color:#E0E0E0")
    ui.pushButton_Sil.setStyleSheet("font-family:Calibri;font-weight:bold;background-color:#f54242;border-style:outset;border-radius:20px;border-width:5px;border-color:#E0E0E0")
    ui.pushButton_Guncelle.setStyleSheet("font-family:Calibri;font-weight:bold;background-color:aqua;border-style:outset;border-radius:20px;border-width:5px;border-color:#E0E0E0")
    ui.pushButton_Listele.setStyleSheet("font-family:Calibri;font-weight:bold;background-color:yellow;border-style:outset;border-radius:20px;border-width:5px;border-color:#E0E0E0")
    ui.pushButton_Filtrele.setStyleSheet("font-family:Calibri;font-weight:bold;background-color:grey;border-style:outset;border-radius:20px;border-width:5px;border-color:#E0E0E0")
def veritabanı_aç():
    try:
        global db,imleç
        db = sqlite3.connect("Film.db")
        imleç = db.cursor()
        sorgu = "Create table if not exists Filmler (Numara INTEGER PRIMARY KEY UNIQUE NOT NULL, Ad TEXT NOT NULL, Yonetmen TEXT NOT NULL, Yıl INTEGER NOT NULL,Puan REAL NOT NULL,Tur TEXT NOT NULL,Durum Text NOT NULL)"
        imleç.execute(sorgu)
        db.commit()
    except:
        print("Veri Tabanı Oluşturulamadı")
def veritabanı_kapat():
    global db
    db.close()



def Film_Ekle():
    try:
        global db,imleç
        veritabanı_aç()
        no = ui.lineEdit_No.text()
        ad = ui.lineEdit_Ad.text()
        yonetmen= ui.lineEdit_Yon.text()
        yıl = ui.lineEdit_Yil.text()
        puan = ui.lineEdit_Puan.text()
        tur = ui.comboBox_Tur.currentText()
        durum = ""
        if ui.radioButton_Izlendi.isChecked():
            durum="İzlendi"
        elif ui.radioButton_Izlenmedi.isChecked():
            durum="İzlenmedi"
        no = int(no)
        yıl =int(yıl)
        puan = float(puan)
        sorgu = "INSERT INTO Filmler (Numara,Ad,Yonetmen,Yıl,Puan,Tur,Durum) VALUES(?,?,?,?,?,?,?)"
        imleç.execute(sorgu,(no,ad,yonetmen,yıl,puan,tur,durum))
        db.commit()
        veritabanı_kapat()
        temizle()
        Film_Listeleme()
        ui.statusbar.showMessage("Film Ekleme Başarılı",3000)
        ui.statusbar.setStyleSheet("color:green;font-size:30px")
    except Exception as hata:
        hata_mesajı(hata)

def Film_Sil():
    global db,imleç
    try:
        secilen_satir = ui.tableWidget_Tablo.selectedItems()
        silinecek_no = secilen_satir[0].text()
        onay_mesajı = QMessageBox.question(pencere,"ONAY","Silmek İstediğinize Emin Misiniz ? ", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        

        if onay_mesajı == QMessageBox.StandardButton.Yes:
            veritabanı_aç()
            sorgu = "DELETE FROM Filmler WHERE Numara = ?"
            imleç.execute(sorgu,(silinecek_no,))
            db.commit()
            veritabanı_kapat()
            Film_Listeleme()
    except Exception as hata:
        hata_mesajı(hata)

def Film_Guncelle():
    global db,imleç
    try:
        no = ui.lineEdit_No.text()
        ad = ui.lineEdit_Ad.text()
        yonetmen= ui.lineEdit_Yon.text()
        yıl = ui.lineEdit_Yil.text()
        puan = ui.lineEdit_Puan.text()
        tur = ui.comboBox_Tur.currentText()
        durum = ""
        if ui.radioButton_Izlendi.isChecked():
                    durum="İzlendi"
        elif ui.radioButton_Izlenmedi.isChecked():
                    durum="İzlenmedi"
        no = int(no)
        yıl =int(yıl)
        puan = float(puan)
        veritabanı_aç()
        sorgu = "UPDATE Filmler SET Ad = ?, Yonetmen = ?,Yıl = ?,Puan = ?, Tur = ? WHERE Numara = ?"
        imleç.execute(sorgu,(ad,yonetmen,yıl,puan,tur,no))
        db.commit()
        veritabanı_kapat()
        temizle()
        Film_Listeleme()
    except Exception as hata:
        hata_mesajı(hata)
 
def Film_Listeleme():
    try:
        global db, imleç
        ui.tableWidget_Tablo.clear()
        
      
        ui.tableWidget_Tablo.setColumnCount(7)
        ui.tableWidget_Tablo.setHorizontalHeaderLabels(("Numara", "Ad", "Yonetmen", "Yıl", "Puan", "Tur", "Durum"))
        ui.tableWidget_Tablo.horizontalHeader().setStyleSheet("color:orange;font-size:14px;font-weight:bold")
        ui.tableWidget_Tablo.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        ui.tableWidget_Tablo.horizontalHeader().setStretchLastSection(True)
        
        veritabanı_aç()
        sorgu = "SELECT * FROM Filmler"
        imleç.execute(sorgu)
        kayitlar = imleç.fetchall()
        ui.tableWidget_Tablo.setRowCount(len(kayitlar))

        for kayıtsatır, kayıtnumarası in enumerate(kayitlar):
            for kayıtsutun, sutunnumarası in enumerate(kayıtnumarası):
                ui.tableWidget_Tablo.setItem(kayıtsatır, kayıtsutun, QTableWidgetItem(str(sutunnumarası)))
        veritabanı_kapat()
    except Exception as hata:
        hata_mesajı(hata)
def Film_Filtrele():
    try:
        global db, imleç
        secilen_tur = ui.comboBox_Tur.currentText()
        
        if secilen_tur == "Seçiniz" or secilen_tur == "":
            Film_Listeleme()
            return

        ui.tableWidget_Tablo.clear()
        ui.tableWidget_Tablo.setColumnCount(7)
        ui.tableWidget_Tablo.setHorizontalHeaderLabels(("Numara", "Ad", "Yonetmen", "Yıl", "Puan", "Tur", "Durum"))
        ui.tableWidget_Tablo.horizontalHeader().setStyleSheet("color:orange;font-size:14px;font-weight:bold")
        ui.tableWidget_Tablo.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        
        veritabanı_aç()
        sorgu = "SELECT * FROM Filmler WHERE Tur = ?"
        imleç.execute(sorgu, (secilen_tur,))
        kayitlar = imleç.fetchall()
        ui.tableWidget_Tablo.setRowCount(len(kayitlar))

        for kayıtsatır, kayıtnumarası in enumerate(kayitlar):
            for kayıtsutun, sutunnumarası in enumerate(kayıtnumarası):
                ui.tableWidget_Tablo.setItem(kayıtsatır, kayıtsutun, QTableWidgetItem(str(sutunnumarası)))
        veritabanı_kapat()
    except Exception as hata:
        hata_mesajı(hata)

def Verileri_Kaydet():
    try:
        veritabanı_aç()
        db.commit()
        veritabanı_kapat()
        ui.statusbar.showMessage("Tüm Filmler Kaydedildi", 3000)
        ui.statusbar.setStyleSheet("color:green;font-size:20px;font-weight:bold")
    except Exception as hata:
        hata_mesajı(hata)

def Cikis_Yap():
    onay = QMessageBox.question(
        pencere, 
        "Çıkış Onayı", 
        "Uygulamadan çıkmak istediğinize emin misiniz?", 
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
    )
    if onay == QMessageBox.StandardButton.Yes:
        pencere.close()




uygulama=QApplication(sys.argv)
pencere= QMainWindow()
ui=Ui_MainWindow()
ui.setupUi(pencere)
pencere.show() # Tüm bu işlemlerden sonra doldurulmuş olan pencereyi gösteriyoruz
stil_yukle()
Film_Listeleme()

ui.pushButton_Ekle.clicked.connect(Film_Ekle)
ui.pushButton_Sil.clicked.connect(Film_Sil)
ui.pushButton_Guncelle.clicked.connect(Film_Guncelle)
ui.pushButton_Listele.clicked.connect(Film_Listeleme)
ui.pushButton_Filtrele.clicked.connect(Film_Filtrele)
ui.pushButton_Kaydet.clicked.connect(Verileri_Kaydet)
ui.pushButton_Cikis.clicked.connect(Cikis_Yap)

uygulama.exec()