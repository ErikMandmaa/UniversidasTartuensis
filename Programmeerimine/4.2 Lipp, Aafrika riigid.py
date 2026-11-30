import tkinter as tk

def joonista_lipp():
    aken = tk.Tk()
    aken.title("Lipp")
    aken.configure(bg='white')
    
    # Loome canvas'e
    laius = 600
    korgus = 400
    canvas = tk.Canvas(aken, width=laius, height=korgus, bg='white')
    canvas.pack()
    
    # Keenia lipu värvid
    must = '#000000'
    punane = '#BB0000'
    roheline = '#006600'
    valge = '#FFFFFF'
    
    # Lipu ribade kõrgused
    riba_korgus = korgus / 6
    
    # Joonistame horisontaalsed ribad
    # Roheline riba
    canvas.create_rectangle(0, 0, laius, riba_korgus, fill=roheline, outline='')
    
    # Valge riba
    canvas.create_rectangle(0, riba_korgus, laius, 2*riba_korgus, fill=valge, outline='')
    
    # Must riba
    canvas.create_rectangle(0, 2*riba_korgus, laius, 4*riba_korgus, fill=must, outline='')
    
    # Valge riba
    canvas.create_rectangle(0, 4*riba_korgus, laius, 5*riba_korgus, fill=valge, outline='')
    
    # Punane riba
    canvas.create_rectangle(0, 5*riba_korgus, laius, korgus, fill=punane, outline='')
    
    # Keskel olev Masai kilp ja odad
    kesk_x = laius / 2
    kesk_y = korgus / 2
    
    # Kilbi mõõtmed
    kilp_laius = 140
    kilp_korgus = 200
    
    # Joonistame Masai kilbi (ovaal kujuline)
    kilp_x1 = kesk_x - kilp_laius/2
    kilp_y1 = kesk_y - kilp_korgus/2
    kilp_x2 = kesk_x + kilp_laius/2
    kilp_y2 = kesk_y + kilp_korgus/2
    
    # Kilbi taust (punane)
    canvas.create_oval(kilp_x1, kilp_y1, kilp_x2, kilp_y2, fill=punane, outline=valge, width=3)
    
    # Kilbi must kontuur
    canvas.create_oval(kilp_x1, kilp_y1, kilp_x2, kilp_y2, fill='', outline=must, width=2)
    
    # Valged mustrid kilbil (horisontaalsed jooned)
    mustri_arv = 6
    for i in range(mustri_arv):
        y = kilp_y1 + (kilp_korgus / (mustri_arv + 1)) * (i + 1)
        # Arvutame ovaali laiuse antud kõrgusel
        nurk = (y - kesk_y) / (kilp_korgus/2)
        if abs(nurk) < 1:
            laius_koef = (1 - nurk**2) ** 0.5
            x1 = kesk_x - (kilp_laius/2) * laius_koef
            x2 = kesk_x + (kilp_laius/2) * laius_koef
            canvas.create_line(x1, y, x2, y, fill=valge, width=4)
    
    # Joonistame kaks oda kilbi taga
    oda_pikkus = 280
    oda_nihke = 40
    
    # Vasak oda
    oda1_x1 = kesk_x - oda_nihke
    oda1_y1 = kesk_y - oda_pikkus/2
    oda1_x2 = kesk_x - oda_nihke
    oda1_y2 = kesk_y + oda_pikkus/2
    canvas.create_line(oda1_x1, oda1_y1, oda1_x2, oda1_y2, fill=must, width=6)
    
    # Parem oda
    oda2_x1 = kesk_x + oda_nihke
    oda2_y1 = kesk_y - oda_pikkus/2
    oda2_x2 = kesk_x + oda_nihke
    oda2_y2 = kesk_y + oda_pikkus/2
    canvas.create_line(oda2_x1, oda2_y1, oda2_x2, oda2_y2, fill=must, width=6)
    
    # Odade otsad (teravik)
    teravik_korgus = 30
    teravik_laius = 15
    
    # Vasaku oda teravik
    canvas.create_polygon(
        oda1_x1, oda1_y1,
        oda1_x1 - teravik_laius, oda1_y1 + teravik_korgus,
        oda1_x1 + teravik_laius, oda1_y1 + teravik_korgus,
        fill=valge, outline=must, width=2
    )
    
    # Parema oda teravik
    canvas.create_polygon(
        oda2_x1, oda2_y1,
        oda2_x1 - teravik_laius, oda2_y1 + teravik_korgus,
        oda2_x1 + teravik_laius, oda2_y1 + teravik_korgus,
        fill=valge, outline=must, width=2
    )
    
    aken.mainloop()

if __name__ == "__main__":
    joonista_lipp()