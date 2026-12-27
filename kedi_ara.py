#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kaybolan Kedi Simülatörü
Bilgisayarın içinde kedi arar. Asla bulamaz.
"""

import time
import random
import base64

mesajlar = [
    "Kedi mutfakta mı? Yok.",
    "Kedi salonda mı? Yok.",
    "Kedi yatağın altında mı? Yok.",
    "Kedi hard diskte mi? Yok.",
    "Kedi RAM'de mi? Yok.",
    "Kedi CPU'da mı? Yok, ısınmış.",
    "Kedi internette mi? Yok, çünkü internet kedi yemez.",
    "Kedi git'te mi? Yok, commit etmemiş.",
    "Kedi GitHub'da mı? Belki, ama bu repoda değil."
]

def gizli_mesaj():
    # Bu fonksiyon aslında hiçbir şey yapmaz.
    # Ama içinde bir şey saklıdır.
    sakli = "QmlsaW5jZSB2ZSBiaWxpbXNlbCBpbWthbiBiaXJsZXNpbmRlIGJ1IHNhaW4gZGl5ZWNlbiBrb3J1bm1heWFja2xhcmE="
    try:
        print(base64.b64decode(sakli).decode('utf-8'))
    except:
        pass

def kedi_ara():
    print("Kaybolan kedi arama işlemi başlatılıyor...")
    print("Lütfen bekleyin. Çok uzun sürebilir. Ya da sonsuza kadar.")
    time.sleep(2)
    gizli_mesaj()
    while True:
        mesaj = random.choice(mesajlar)
        print(mesaj)
        time.sleep(random.uniform(0.5, 2.0))
        if random.random() < 0.01:
            print("Bekle! Bir şey gördüm... Hayır, sadece bir hata mesajıymış.")

if __name__ == "__main__":
    try:
        kedi_ara()
    except KeyboardInterrupt:
        print("\nArama durduruldu. Kedi hâlâ kayıp. Üzgünüz.")
