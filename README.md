# BookShelf – aplikacja webowa do zarządzania użytkownikami, książkami i wypożyczeniami

## 🎯 Temat projektu

Celem projektu jest stworzenie prostej aplikacji webowej działającej w środowisku Docker,
z interfejsem użytkownika i bazą danych PostgreSQL, spełniającej wymagania:

- aplikacja uruchamiana przez `docker compose up`,
- minimum 2 kontenery (backend + baza danych),
- minimum 3 funkcjonalności (na ocenę 4),
- repozytorium z plikiem README.md.

## 👥 Autorzy

- Valerii Khrystosenko, nr indeksu: 59227  
- Illia Stopler, nr indeksu: 59228  

## 🛠️ Zastosowane technologie

- Język programowania: **Python**
- Framework webowy: **Flask**
- Baza danych: **PostgreSQL**
- ORM: **SQLAlchemy**
- Uruchomienie: **Docker + Docker Compose**

## ✔️ Funkcjonalności

Projekt zawiera **3 kompletne funkcjonalności**:

1. **CRUD użytkowników**
   - Dodawanie, edycja, usuwanie użytkowników
   - Przeglądanie listy

2. **CRUD książek**
   - Dodawanie, edycja, usuwanie
   - Lista wszystkich książek

3. **CRUD wypożyczeń**
   - Tworzenie wypożyczenia (powiązanie książki z użytkownikiem)
   - Oznaczanie zwrotu książki
   - Usuwanie wypożyczenia
   - Lista wypożyczeń


## 🚀 Uruchomienie projektu

### 1️⃣ Pobierz repozytorium

w terminale

git clone <URL_REPOZYTORIUM>
cd bookshelf


### Uruchom aplikację
docker compose up --build



### Otwórz w przeglądarce:\
host jaki występuje (przykład: Running on http://127.0.0.1:8000  )  


## Wyłączanie kontenerów:

W terminalu:

Ctrl + C lub docker compose down