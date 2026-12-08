import csv
import numpy as np
import matplotlib.pyplot as plt
from tempo import tempo_faktor, einordnen

class Song:


    def __init__(self, titel, artist, jahr, dauer, bpm):
        self.titel = titel
        self.artist = artist
        self.jahr = jahr
        self.dauer = dauer
        self.bpm = bpm
        if not titel or not artist:
            raise ValueError("Der Song muss einen Künstler und einen Titel haben")

    def __str__(self):
        return f"{self.titel} - {self.artist} {self.jahr} {self.dauer_formatiert()} BPM: {self.bpm}"


    def dauer_formatiert(self):
        minutes = self.dauer // 60
        seconds = self.dauer % 60
        return f"{minutes}:{seconds:02d}"

def main():
    songs = lade_songs(dateiname="actual_practice/song.csv")
    print(f"{len(songs)} songs geladen")
    for song in songs:
        print(song)
    
    sortiert = sortieren(songs, nach="bpm", absteigend=True)
    

    print("Sortiert nach bpm:")
    for song in sortiert:
        print(song)


    sortiert = filtere_nach_artist(songs, artist="Dua Lipa")

    print("Gefiltert nach Dua Lipa:")
    for song in sortiert:
        print(song)


    sortiert = sortieren(songs, nach="dauer", absteigend=True)
    

    for song in sortiert[:3]:
        print(song)

    artist_set = set(song.artist for song in songs)
    print("Alle Künstler:", len(artist_set))
    print(sorted(artist_set))  

    durchschnitt, median, minimum, maximum = bpm_statistik(songs)
    print(f"BPM Statistik: Durchschnitt: {durchschnitt:.2f}, Median: {median:.2f}, Minimum: {minimum}, Maximum: {maximum}")

    nightcore = tempo_aendern(songs, faktor=1.125)
    print("Neue BPM Werte nach Tempoänderung:")
    print(nightcore)

    slowed = tempo_aendern(songs, faktor=0.875)
    print("Neue BPM Werte nach Tempoänderung (Slowed):")
    print(slowed)

    #zeige_bpm_diagram(songs)

    dua_lipa_songs = filtere_nach_artist(songs, artist="Dua Lipa")
    speichere_songs(dua_lipa_songs, dateiname="actual_practice/dua_lipa_songs.csv")

    print("\nAnpassung auf 128 BPM:")
    for song in songs:
        faktor = tempo_faktor(song.bpm, 128)
        print(f"{song.titel}: Faktor {faktor:.2f} – {einordnen(faktor)}")


def lade_songs(dateiname):

    try:
        with open(dateiname, "r") as file:
            reader = csv.DictReader(file)
            songs = []
            for row in reader:
                titel = row.get("titel", "")
                artist = row.get("artist", "")
                jahr = row.get("jahr", 0)
                dauer = row.get("dauer", 0)
                bpm = row.get("bpm", 0)
                song = Song(titel, artist, int(jahr), int(dauer), int(bpm))
                songs.append(song)
            return songs
    except FileNotFoundError as e:
        print(f"Fehler beim Laden der Songs: {e}")
    except ValueError as e:
        print(f"Fehler beim Erstellen eines Songs: {e}")
    return []

def filtere_nach_artist(songs, artist):
    return [song for song in songs if song.artist.lower() == artist.lower()]

def sortieren(songs, nach="jahr", absteigend=False):
   return sorted(songs, key=lambda song: getattr(song, nach), reverse=absteigend)

def bpm_statistik(songs):
    array = np.array([song.bpm for song in songs])
    mean_bpm = np.mean(array)
    median_bpm = np.median(array)
    min_bpm = np.min(array)
    max_bpm = np.max(array)
    return mean_bpm, median_bpm, min_bpm, max_bpm

def tempo_aendern(songs, faktor):
    array = np.array([song.bpm for song in songs])
    array = array * faktor
    return array

def zeige_bpm_diagram(songs):
    sortiert = sortieren(songs, nach="bpm", absteigend=True)
    titel = [song.titel for song in sortiert]
    bpms = [song.bpm for song in sortiert]
    plt.bar(titel, bpms, color='blue', alpha=0.7)
    plt.ylabel("BPM")
    plt.xlabel("Songtitel")
    plt.title("BPM Diagramm der Songs")
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.show()

def speichere_songs(songs, dateiname):
    with open(dateiname, "w", newline="") as file:
        fieldnames = ["titel", "artist", "jahr", "dauer", "bpm"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for song in songs:
            writer.writerow({
                "titel": song.titel,
                "artist": song.artist,
                "jahr": song.jahr,
                "dauer": song.dauer,
                "bpm": song.bpm
            })



main()