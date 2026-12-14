#!/usr/bin/env python3
# Sonsuz Tembellik Asistanı - Hiçbir şey yapmayan en ciddi kod

import time
import random

def tembellik_yap():
    print("Bugün çok önemli işler var...")
    time.sleep(2)
    print("Ama yorgunluk seviyem: Sonsuz.")
    time.sleep(1)
    
    bahaneler = [
        "Yarın yaparım, söz.",
        "Kahve bitti, o yüzden olmaz.",
        "Evrenin dengesini bozmamak için erteledim.",
        "Bu iş çok ciddi, ciddi şeyleri ertelemek lazım.",
        "Kayyum atansa bile bu işi yapmazdım."  # gizli siyasi dokunuş
    ]
    
    while True:
        print(random.choice(bahaneler))
        print("...devam ediyor (asla bitmez)...")
        time.sleep(random.uniform(3, 7))
        print("Hala yarın.")

if __name__ == "__main__":
    print("Sonsuz Tembellik Asistanı başlatılıyor...")
    print("(Ctrl+C ile durdurabilirsiniz ama durdurmak da bir iştir, o yüzden durdurmayın.)")
    tembellik_yap()
