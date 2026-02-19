# Secure Product Intelligence Pipeline

##  Përshkrimi i Projektit

Ky projekt implementon një pipeline të sigurt për përpunimin e të dhënave, i cili:

1. Scrape-on të dhëna produktesh nga një website i jashtëm.
2. Pastron dhe përpunon të dhënat e marra.
3. Pasuron të dhënat duke përdorur një API reale për kursin e këmbimit valutor.
4. Enkripton fushat sensitive duke përdorur enkriptim simetrik.
5. Ruaj të dhënat e përpunuara dhe të enkriptuara në një databazë SQLite.

Sistemi është ndërtuar me arkitekturë modulare për të siguruar ndarje të qartë të përgjegjësive dhe organizim profesional të kodit.

---

##  Arkitektura e Projektit

Struktura e projektit është e ndarë në module:

app/
- scraping/        → Web scraping
- processing/      → Përpunimi i të dhënave
- api/             → Integrimi me API
- security/        → Enkriptimi
- storage/         → Ruajtja në SQLite
- main.py          → Pika hyrëse e sistemit

---

##  Rrjedha e të Dhënave

1. Web Scraping
   - Marrja e HTML me requests
   - Analizimi me BeautifulSoup

2. Përpunimi
   - Pastrimi i çmimit
   - Konvertimi i rating
   - Normalizimi i të dhënave

3. Integrimi me API
   - Marrja e kursit GBP → EUR
   - Llogaritja e price_eur

4. Enkriptimi
   - Enkriptimi i titullit me Fernet (AES-based)
   - Çelësi ruhet në .env

5. Ruajtja
   - Krijimi i databazës SQLite
   - Ruajtja e të dhënave të enkriptuara

---

##  Siguria

- Algoritmi: Fernet (AES-based symmetric encryption)
- SECRET_KEY ruhet në .env
- .env përjashtohet nga Git përmes .gitignore
- Titulli ruhet vetëm në formë të enkriptuar në databazë

---

##  Teknologjitë

- Python 3
- requests
- BeautifulSoup4
- cryptography
- python-dotenv
- SQLite3
- Git

---

##  Si Ekzekutohet

1. Instalo varësitë:

pip install -r requirements.txt

2. Sigurohu që .env përmban:

SECRET_KEY=çelësi_i_gjeneruar

3. Ekzekuto aplikacionin:

python app/main.py

4. Databaza krijohet në:

data/books.db
