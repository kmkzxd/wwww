import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# --- ZMIENNE KONFIGURACYJNE ---
KOLOR_SNIEGU = "#F4F9FF"
KOLOR_STROJU_CIEN = "#145A2E"
KOLOR_CZAPKI = "#232931"        # Ciemna "czapka złodziejka"
KOLOR_SKORY = "#FFD1B3"
KOLOR_BRODY = "#FFFFFF"
KOLOR_WORKA = "#C68B59"
KOLOR_PIERNIKA = "#A45A2A"      # Ciasteczkowy domek z piernika
KOLOR_PIERNIKA_CIEN = "#7D401B"
KOLOR_LUKRU = "#FFFDF9"
KOLOR_LAMPIONOW = ["#FF4D4D", "#FFD166", "#06D6A0", "#4CC9F0"]
ZIARNO_LOSOWE = 42
CZY_GRUBSZY = True              # Flaga sterująca grubością Mikołaja


def rysuj_swiateczne_tlo(ax, kolor_nieba_gora, kolor_nieba_dol):
    """Rysuje nocne niebo, świecące gwiazdy, girlandę z lampek i zaspy śnieżne."""
    ax.add_patch(patches.Rectangle((-10, 2), 20, 8, facecolor=kolor_nieba_gora, edgecolor="none"))
    ax.add_patch(patches.Rectangle((-10, -10), 20, 12, facecolor=kolor_nieba_dol, edgecolor="none"))
    ax.add_patch(patches.Circle((6.8, 7.4), 0.95, facecolor="#FFF3B0", edgecolor="none", alpha=0.95))

    rng = np.random.default_rng(ZIARNO_LOSOWE)
    for i in range(35):
        gx = rng.uniform(-9.2, 9.2)
        gy = rng.uniform(1.8, 9.2)
        if i % 5 == 0:
            rozmiar = 0.22
            t1 = patches.Polygon(
                [[gx, gy + rozmiar], [gx - rozmiar * 0.7, gy - rozmiar * 0.6], [gx + rozmiar * 0.7, gy - rozmiar * 0.6]],
                closed=True, facecolor="#FFF8C9", edgecolor="none", alpha=0.85
            )
            t2 = patches.Polygon(
                [[gx, gy - rozmiar], [gx - rozmiar * 0.7, gy + rozmiar * 0.6], [gx + rozmiar * 0.7, gy + rozmiar * 0.6]],
                closed=True, facecolor="#FFF8C9", edgecolor="none", alpha=0.85
            )
            ax.add_patch(t1)
            ax.add_patch(t2)
        else:
            ax.add_patch(patches.Circle((gx, gy), 0.05, facecolor="#FFFFFF", edgecolor="none", alpha=0.75))

    x_linii = np.linspace(-10, 10, 100)
    y_linii = 8.7 - 0.32 * np.abs(np.sin(x_linii * 0.6))
    ax.plot(x_linii, y_linii, color="#2D3748", linewidth=2.5)

    for idx, x_lamp in enumerate(np.arange(-8.5, 9.0, 1.7)):
        y_lamp = 8.7 - 0.32 * abs(np.sin(x_lamp * 0.6)) - 0.18
        kolor = KOLOR_LAMPIONOW[idx % len(KOLOR_LAMPIONOW)]
        ax.add_patch(patches.Circle((x_lamp, y_lamp), 0.16, facecolor=kolor, edgecolor="#1A202C", linewidth=1))

    zaspa = patches.Polygon(
        [[-10, -10], [-10, -4.2], [-4, -3.5], [2, -4.4], [10, -3.7], [10, -10]],
        closed=True, facecolor=KOLOR_SNIEGU, edgecolor="none"
    )
    ax.add_patch(zaspa)
    ax.add_patch(patches.Ellipse((-5.5, -4.0), 8.5, 2.2, facecolor=KOLOR_SNIEGU, edgecolor="none"))
    ax.add_patch(patches.Ellipse((4.5, -4.1), 9.5, 2.4, facecolor=KOLOR_SNIEGU, edgecolor="none"))


def rysuj_domek_z_ciastek(ax, x_domek=5.4, y_baza=-4.1):
    """Rysuje świąteczny domek z piernika / ciastek z lukrem, oknami i cukierkami."""
    szer_domku = 3.8
    wys_sciany = 2.5

    # Główna ściana ciasteczkowego domku
    ax.add_patch(patches.Rectangle(
        (x_domek - szer_domku / 2, y_baza), szer_domku, wys_sciany,
        facecolor=KOLOR_PIERNIKA, edgecolor=KOLOR_PIERNIKA_CIEN, linewidth=2
    ))

    # Lukrowa polewa ściekająca z dachu na ścianę (fale z małych kółek)
    dach_y = y_baza + wys_sciany
    for fx in np.linspace(x_domek - szer_domku / 2 + 0.15, x_domek + szer_domku / 2 - 0.15, 11):
        dlugosc_lukru = 0.25 if int(abs(fx * 10)) % 2 == 0 else 0.42
        ax.add_patch(patches.Rectangle(
            (fx - 0.11, dach_y - dlugosc_lukru), 0.22, dlugosc_lukru,
            facecolor=KOLOR_LUKRU, edgecolor="none"
        ))
        ax.add_patch(patches.Circle(
            (fx, dach_y - dlugosc_lukru), 0.11,
            facecolor=KOLOR_LUKRU, edgecolor="none"
        ))

    # Dwuspadowy dach z piernika + gruba lukrowa krawędź
    dach = patches.Polygon(
        [
            [x_domek - szer_domku / 2 - 0.35, dach_y - 0.05],
            [x_domek, dach_y + 1.85],
            [x_domek + szer_domku / 2 + 0.35, dach_y - 0.05],
        ],
        closed=True, facecolor="#8C4A22", edgecolor=KOLOR_PIERNIKA_CIEN, linewidth=2
    )
    ax.add_patch(dach)

    # Lukrowy pas na krawędziach dachu
    ax.plot(
        [x_domek - szer_domku / 2 - 0.35, x_domek, x_domek + szer_domku / 2 + 0.35],
        [dach_y - 0.05, dach_y + 1.85, dach_y - 0.05],
        color=KOLOR_LUKRU, linewidth=5.5, solid_capstyle="round"
    )

    # Cukierkowe "guziki" / draże na dachu w pętli
    kolory_drazy = ["#FF4D4D", "#4CC9F0", "#FFD166", "#06D6A0"]
    for idx, (dx, dy) in enumerate([
        (-0.85, 0.65), (0.0, 1.25), (0.85, 0.65), (-0.42, 0.95), (0.42, 0.95)
    ]):
        ax.add_patch(patches.Circle(
            (x_domek + dx, dach_y + dy), 0.16,
            facecolor=kolory_drazy[idx % len(kolory_drazy)], edgecolor=KOLOR_LUKRU, linewidth=1.2
        ))

    # Drzwi z lukrową ramką i klamką
    drzwi_x = x_domek - 0.42
    ax.add_patch(patches.Rectangle(
        (drzwi_x, y_baza), 0.84, 1.35,
        facecolor="#5C2D12", edgecolor=KOLOR_LUKRU, linewidth=2
    ))
    ax.add_patch(patches.Circle((drzwi_x + 0.68, y_baza + 0.65), 0.08, facecolor="#FFD166"))

    # Dwa okienka z białymi szprosami (krzyżykami z linii)
    for ox in [x_domek - 1.25, x_domek + 0.75]:
        oy = y_baza + 1.15
        ax.add_patch(patches.Rectangle(
            (ox, oy), 0.55, 0.55,
            facecolor="#FFF3B0", edgecolor=KOLOR_LUKRU, linewidth=1.8
        ))
        ax.plot([ox + 0.275, ox + 0.275], [oy, oy + 0.55], color=KOLOR_LUKRU, linewidth=1.3)
        ax.plot([ox, ox + 0.55], [oy + 0.275, oy + 0.275], color=KOLOR_LUKRU, linewidth=1.3)


def rysuj_zielony_stroj_i_worek(ax, kolor_stroju, ilosc_prezentow, x_srodek=-2.6, y_baza=-4.2):
    """Rysuje Mikołaja z ustawionym kolorem stroju oraz ilością prezentów w worku."""
    szer_brzucha = 4.2 if CZY_GRUBSZY else 2.9
    wys_brzucha = 3.1 if CZY_GRUBSZY else 2.6

    # Spodnie i buty
    ax.add_patch(patches.Rectangle((x_srodek - 1.30, y_baza + 0.35), 0.95, 1.40, facecolor=KOLOR_STROJU_CIEN, edgecolor="#0E3B1E", linewidth=1.5))
    ax.add_patch(patches.Rectangle((x_srodek + 0.35, y_baza + 0.35), 0.95, 1.40, facecolor=KOLOR_STROJU_CIEN, edgecolor="#0E3B1E", linewidth=1.5))
    ax.add_patch(patches.Rectangle((x_srodek - 1.45, y_baza), 1.15, 0.42, facecolor="#1A202C", edgecolor="black", linewidth=1.5))
    ax.add_patch(patches.Rectangle((x_srodek + 0.30, y_baza), 1.15, 0.42, facecolor="#1A202C", edgecolor="black", linewidth=1.5))

    # Brzuch / tułów
    ax.add_patch(patches.Ellipse(
        (x_srodek, y_baza + 2.50), szer_brzucha, wys_brzucha,
        facecolor=kolor_stroju, edgecolor="#0E3B1E", linewidth=2
    ))
    ramiona = patches.Polygon(
        [
            [x_srodek - szer_brzucha * 0.40, y_baza + 2.65],
            [x_srodek + szer_brzucha * 0.40, y_baza + 2.65],
            [x_srodek + 1.20, y_baza + 4.05],
            [x_srodek - 1.20, y_baza + 4.05],
        ],
        closed=True, facecolor=kolor_stroju, edgecolor="#0E3B1E", linewidth=2
    )
    ax.add_patch(ramiona)

    # Białe elementy stroju
    ax.add_patch(patches.Rectangle((x_srodek - 0.17, y_baza + 1.15), 0.34, 2.85, facecolor="#F7FAFC", edgecolor="none"))

    # Pas
    szer_paska = szer_brzucha * 0.94
    ax.add_patch(patches.Rectangle(
        (x_srodek - szer_paska / 2, y_baza + 2.22), szer_paska, 0.42,
        facecolor="#1A202C", edgecolor="black", linewidth=1.3
    ))
    ax.add_patch(patches.Rectangle((x_srodek - 0.34, y_baza + 2.13), 0.68, 0.60, facecolor="none", edgecolor="#F6C90E", linewidth=3.0))

    # Ręce
    odchylenie_x = 0.40 if CZY_GRUBSZY else 0.0
    ax.add_patch(patches.Polygon(
        [
            [x_srodek - 1.20 - odchylenie_x, y_baza + 3.75],
            [x_srodek - 2.50 - odchylenie_x, y_baza + 2.60],
            [x_srodek - 2.10 - odchylenie_x, y_baza + 2.22],
            [x_srodek - 1.00 - odchylenie_x, y_baza + 3.18],
        ],
        closed=True, facecolor=kolor_stroju, edgecolor="#0E3B1E", linewidth=1.5
    ))
    ax.add_patch(patches.Circle((x_srodek - 2.38 - odchylenie_x, y_baza + 2.38), 0.34, facecolor="#FFFFFF", edgecolor="#CBD5E0", linewidth=1.5))

    ax.add_patch(patches.Polygon(
        [
            [x_srodek + 1.20 + odchylenie_x, y_baza + 3.75],
            [x_srodek + 2.50 + odchylenie_x, y_baza + 2.70],
            [x_srodek + 2.12 + odchylenie_x, y_baza + 2.26],
            [x_srodek + 1.00 + odchylenie_x, y_baza + 3.18],
        ],
        closed=True, facecolor=kolor_stroju, edgecolor="#0E3B1E", linewidth=1.5
    ))
    ax.add_patch(patches.Circle((x_srodek + 2.38 + odchylenie_x, y_baza + 2.48), 0.34, facecolor="#FFFFFF", edgecolor="#CBD5E0", linewidth=1.5))

    # --- WOREK PREZENTÓW ---
    wx = x_srodek + 3.35
    wy = y_baza + 0.1

    ax.add_patch(patches.Ellipse((wx, wy + 1.35), 2.55, 2.7, facecolor=KOLOR_WORKA, edgecolor="#6B4423", linewidth=2))
    ax.add_patch(patches.Polygon(
        [[wx - 0.45, wy + 2.55], [wx + 0.45, wy + 2.55], [wx + 0.82, wy + 3.15], [wx - 0.82, wy + 3.15]],
        closed=True, facecolor=KOLOR_WORKA, edgecolor="#6B4423", linewidth=2
    ))
    ax.add_patch(patches.Rectangle((wx - 0.55, wy + 2.45), 1.1, 0.22, facecolor="#E63946", edgecolor="#780000", linewidth=1))

    # Dynamiczne prezenty w zależności od wyboru użytkownika
    prezenty_konfig = [
        {"dx_box": -0.55, "dy_box": 3.05, "w": 0.52, "h": 0.52, "c_box": "#3A86FF", "c_ribbon": "#FFD166"},
        {"dx_box": 0.04, "dy_box": 3.00, "w": 0.48, "h": 0.48, "c_box": "#FF006E", "c_ribbon": "#FFFFFF"},
        {"dx_box": -0.25, "dy_box": 3.35, "w": 0.45, "h": 0.40, "c_box": "#4CC9F0", "c_ribbon": "#FF4D4D"},
        {"dx_box": -0.70, "dy_box": 2.80, "w": 0.40, "h": 0.40, "c_box": "#06D6A0", "c_ribbon": "#FFD166"}
    ]

    for idx in range(min(ilosc_prezentow, len(prezenty_konfig))):
        p = prezenty_konfig[idx]
        ax.add_patch(patches.Rectangle((wx + p["dx_box"], wy + p["dy_box"]), p["w"], p["h"], facecolor=p["c_box"], edgecolor="#1D3557", linewidth=1.2))
        ax.add_patch(patches.Rectangle((wx + p["dx_box"] + p["w"]/2 - 0.04, wy + p["dy_box"]), 0.08, p["h"], facecolor=p["c_ribbon"], edgecolor="none"))


def rysuj_glowe_brode_i_czapke(ax, dlugosc_brody, dlugosc_czapki, x_srodek=-2.6, y_glowy=1.00):
    """Rysuje twarz, czapkę o regulowanej wysokości oraz brodę o regulowanej długości."""
    szer_twarzy = 2.40 if CZY_GRUBSZY else 2.1

    ax.add_patch(patches.Ellipse((x_srodek, y_glowy), szer_twarzy, 2.00, facecolor=KOLOR_SKORY, edgecolor="#D99B78", linewidth=1.8))
    ax.add_patch(patches.Circle((x_srodek - 0.40, y_glowy + 0.14), 0.12, facecolor="#1A202C"))
    ax.add_patch(patches.Circle((x_srodek + 0.40, y_glowy + 0.14), 0.12, facecolor="#1A202C"))
    ax.add_patch(patches.Circle((x_srodek - 0.60, y_glowy - 0.08), 0.17, facecolor="#F4978E", edgecolor="none", alpha=0.55))
    ax.add_patch(patches.Circle((x_srodek + 0.60, y_glowy - 0.08), 0.17, facecolor="#F4978E", edgecolor="none", alpha=0.55))
    ax.add_patch(patches.Ellipse((x_srodek, y_glowy - 0.12), 0.36, 0.25, facecolor="#F4A28C", edgecolor="#C97A63", linewidth=1))

    # Regulowana broda (dlugosc_brody wpływa na dolny wierzchołek trójkąta)
    broda_baza = patches.Polygon(
        [
            [x_srodek - 1.15, y_glowy - 0.25],
            [x_srodek + 1.15, y_glowy - 0.25],
            [x_srodek, y_glowy - dlugosc_brody],
        ],
        closed=True, facecolor=KOLOR_BRODY, edgecolor="#D6E0EB", linewidth=1.5
    )
    ax.add_patch(broda_baza)

    pozycje_lokow = [
        (-0.98, -0.55, 0.38), (-0.75, -1.05, 0.40), (-0.40, -1.58, 0.40),
        (0.0, -dlugosc_brody + 0.2, 0.44), (0.40, -1.58, 0.40), (0.75, -1.05, 0.40),
        (0.98, -0.55, 0.38), (-0.26, -1.12, 0.42), (0.26, -1.12, 0.42)
    ]
    for lx, ly, promien in pozycje_lokow:
        ax.add_patch(patches.Circle((x_srodek + lx, y_glowy + ly), promien, facecolor=KOLOR_BRODY, edgecolor="none"))

    ax.add_patch(patches.Ellipse((x_srodek - 0.35, y_glowy - 0.38), 0.72, 0.27, angle=-12, facecolor=KOLOR_BRODY, edgecolor="#CBD5E0", linewidth=1))
    ax.add_patch(patches.Ellipse((x_srodek + 0.35, y_glowy - 0.38), 0.72, 0.27, angle=12, facecolor=KOLOR_BRODY, edgecolor="#CBD5E0", linewidth=1))

    # Czapka ze zmienną wysokością (dlugosc_czapki steruje szczytem czapki)
    kopula = patches.Polygon(
        [
            [x_srodek - 1.12, y_glowy + 0.46],
            [x_srodek - 0.88, y_glowy + 0.46 + dlugosc_czapki*0.8],
            [x_srodek, y_glowy + 0.46 + dlugosc_czapki],
            [x_srodek + 0.88, y_glowy + 0.46 + dlugosc_czapki*0.8],
            [x_srodek + 1.12, y_glowy + 0.46],
        ],
        closed=True, facecolor=KOLOR_CZAPKI, edgecolor="#0F1318", linewidth=1.8
    )
    ax.add_patch(kopula)

    mankiet = patches.Rectangle(
        (x_srodek - 1.18, y_glowy + 0.34), 2.36, 0.46,
        facecolor="#181C22", edgecolor="#0F1318", linewidth=1.8
    )
    ax.add_patch(mankiet)


def rysuj_platki_sniegu(ax, liczba):
    """Rysuje płatki śniegu."""
    rng = np.random.default_rng(ZIARNO_LOSOWE + 100)
    for _ in range(liczba):
        sx = rng.uniform(-9.8, 9.8)
        sy = rng.uniform(-3.5, 8.2)
        wielkosc = rng.uniform(0.04, 0.18)
        if wielkosc >= 0.11:
            ax.plot([sx - wielkosc, sx + wielkosc], [sy, sy], color="#FFFFFF", linewidth=1.1, alpha=0.85)
            ax.plot([sx, sx], [sy - wielkosc, sy + wielkosc], color="#FFFFFF", linewidth=1.1, alpha=0.85)
        else:
            ax.add_patch(patches.Circle((sx, sy), wielkosc * 0.65, facecolor="#FFFFFF", edgecolor="none", alpha=0.8))


def zbuduj_rysunek(kolor_nieba_gora, kolor_nieba_dol, liczba_platkow, kolor_stroju, dlugosc_brody, dlugosc_czapki, ilosc_prezentow):
    """Tworzy figurę matplotlib z całą zimową sceną i zwraca obiekt fig."""
    fig, ax = plt.subplots(figsize=(10, 7))

    ax.set_xlim(-10, 10)
    ax.set_ylim(-6, 10)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.patch.set_facecolor(kolor_nieba_gora)

    rysuj_swiateczne_tlo(ax, kolor_nieba_gora, kolor_nieba_dol)
    rysuj_domek_z_ciastek(ax, x_domek=5.6, y_baza=-4.1)
    rysuj_zielony_stroj_i_worek(ax, kolor_stroju=kolor_stroju, ilosc_prezentow=ilosc_prezentow, x_srodek=-2.8, y_baza=-4.2)
    rysuj_glowe_brode_i_czapke(ax, dlugosc_brody=dlugosc_brody, dlugosc_czapki=dlugosc_czapki, x_srodek=-2.8, y_glowy=1.00)
    rysuj_platki_sniegu(ax, liczba=liczba_platkow)

    plt.tight_layout()
    return fig


def main():
    st.set_page_config(page_title="Świąteczny Mikołaj i Domek z Ciastek", page_icon="🎄", layout="wide")
    st.title("🎄 Świąteczny Mikołaj i domek z ciastek")

    # --- PANEL BOCZNY (KONTROLKI) ---
    with st.sidebar:
        st.header("Personalizacja sceny")
        imie = st.text_input("Twoje imię", value="Przyjacielu")
        liczba_platkow = st.slider("Liczba płatków śniegu", min_value=0, max_value=250, value=90, step=10)

        # --- NOWE OPCJE MODYFIKACJI MIKOŁAJA ---
        st.subheader("Ustawienia Mikołaja")
        dlugosc_brody = st.slider("Długość brody", min_value=1.0, max_value=3.0, value=2.2, step=0.1)
        dlugosc_czapki = st.slider("Długość czapki", min_value=0.6, max_value=2.0, value=1.0, step=0.1)
        kolor_stroju = st.color_picker("Kolor stroju", value="#1E7F43")
        ilosc_prezentow = st.slider("Ilość prezentów w worku", min_value=0, max_value=4, value=2, step=1)

        motyw = st.selectbox(
            "Wybierz kolor tła",
            ["Granatowa noc", "Świąteczna zieleń", "Zimowy fiolet", "Własny kolor"]
        )

        if motyw == "Granatowa noc":
            kolor_gora, kolor_dol = "#0B1D3A", "#1B3B6F"
        elif motyw == "Świąteczna zieleń":
            kolor_gora, kolor_dol = "#0A2E1D", "#155236"
        elif motyw == "Zimowy fiolet":
            kolor_gora, kolor_dol = "#1F1135", "#3B1E6D"
        else:
            kolor_gora = st.color_picker("Kolor górnego nieba", value="#0B1D3A")
            kolor_dol = st.color_picker("Kolor dolnego nieba", value="#1B3B6F")

    # --- SPERSONALIZOWANE ŻYCZENIA ---
    czyste_imie = imie.strip() if imie.strip() else "Przyjacielu"
    st.success(
        f"✨ Wesołych Świąt, **{czyste_imie}**! Niech ten świąteczny czas będzie pełen ciepła, "
        f"słodkości jak z piernikowego domku i worka pełnego dobrych niespodzianek!"
    )

    # --- RYSUNEK MATPLOTLIB ---
    fig = zbuduj_rysunek(kolor_gora, kolor_dol, liczba_platkow, kolor_stroju, dlugosc_brody, dlugosc_czapki, ilosc_prezentow)
    st.pyplot(fig)
    plt.close(fig)


if __name__ == "__main__":
    main()
