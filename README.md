# Secure Product Intelligence Pipeline

##  Përshkrimi i Projektit

Ky projekt implementon një pipeline të sigurt për përpunimin e të dhënave, i cili:

1. Scrape-on të dhëna produktesh nga një website i jashtëm.
2. Pastron dhe përpunon të dhënat e marra.
3. Pasuron të dhënat duke përdorur një API reale për kursin e këmbimit valutor (GBP → EUR).
4. Enkripton fushat sensitive duke përdorur enkriptim simetrik (AES-based).
5. Ruaj të dhënat e përpunuara dhe të enkriptuara në një databazë SQLite.

Sistemi është ndërtuar me arkitekturë modulare për të siguruar ndarje të qartë të përgjegjësive dhe organizim profesional të kodit.

---

##  Arkitektura e Projektit

Struktura e projektit është e ndarë në module:

app/
│
├── scraping/      → Web scraping  
├── processing/    → Përpunimi dhe normalizimi i të dhënave  
├── api/           → Integrimi me API të jashtme  
├── security/      → Enkriptimi i të dhënave sensitive  
├── storage/       → Ruajtja në SQLite  
└── main.py        → Pika hyrëse e sistemit  

Kjo ndarje siguron modularitet, mirëmbajtje më të lehtë dhe zgjerueshmëri.

---

##  Rrjedha e të Dhënave (Data Flow)

Pipeline funksionon në këtë rend:

1. **Web Scraping**
   - Marrja e HTML me `requests`
   - Përdorimi i `BeautifulSoup` për parsing
   - Nxjerrja e titullit, çmimit, disponueshmërisë dhe rating-ut

2. **Përpunimi i të Dhënave**
   - Pastrimi i çmimit (heqja e simbolit £)
   - Konvertimi i rating nga tekst në numër
   - Normalizimi i strukturës së të dhënave

3. **Integrimi me API**
   - Marrja e kursit aktual GBP → EUR
   - Llogaritja e fushës së re `price_eur`
   - Trajtim i rasteve kur API dështon

4. **Enkriptimi**
   - Enkriptimi i titullit me Fernet (AES-based symmetric encryption)
   - Ngarkimi i SECRET_KEY nga file `.env`

5. **Ruajtja në Databazë**
   - Krijimi automatik i `data/books.db`
   - Ruajtja e të dhënave të përpunuara
   - Ruajtja vetëm e `encrypted_title` në databazë

---

##  Implementimi i Sigurisë

- Algoritmi i përdorur: **Fernet (AES-based symmetric encryption)**
- SECRET_KEY ruhet në file `.env`
- File `.env` përjashtohet nga Git përmes `.gitignore`
- Fusha sensitive (titulli) ruhet vetëm në formë të enkriptuar në databazë
- Nuk ka vlera sensitive hard-coded në kod

---

##  Teknologjitë e Përdorura

- Python 3
- requests
- BeautifulSoup4
- cryptography (Fernet)
- python-dotenv
- SQLite3
- Git (version control)

---

## ▶️ Udhëzime për Ekzekutim

1. Clone repository:            

git clone https://github.com/Xhorxhi20/secure-product-pipeline.git


2. Instalo varësitë:

pip install -r requirements.txt


3. Krijo një file `.env` në root të projektit dhe shto:

SECRET_KEY=çelësi_i_gjeneruar



Nëse nuk keni një SECRET_KEY, mund ta gjeneroni me komandën:
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"



4. Ekzekuto aplikacionin:

python app/main.py



5. Databaza do të krijohet automatikisht në:

data/books.db




##  Rezultati

Sistemi:

- Scrape-on 20 libra
- Përpunon dhe normalizon të dhënat
- Konverton çmimet në EUR përmes API reale
- Enkripton titujt
- Ruaj të dhënat në SQLite në mënyrë të sigurt













