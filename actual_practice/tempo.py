def main():
    original = float(input("BPM Original: "))
    version = float(input("BPM Version: "))
    faktor = tempo_faktor(original, version)
    print(f"Faktor: {faktor: .2f}")
    print(einordnen(faktor))
    

def einordnen(faktor):
     if faktor > 1.05: 
        return "Sped up"
     elif faktor < 0.95:
            return "Slowed"
     else:
        return "Originaltempo"

def tempo_faktor(original, version):
    faktor = version / original
    return faktor

if __name__ == "__main__":
    main()