# suprise_2026

Een Django-site voor je Surprise: inloggen, een gedicht lezen, drie opdrachten maken en – bij succes – de combinatie voor het slot krijgen.

## Snel starten

1) Maak en activeer een virtualenv
- Windows (PowerShell):
  - `python -m venv venv; .\venv\Scripts\Activate.ps1`

2) Installeer dependencies
- `pip install -r requirements.txt`

3) Initialiseer database & seed data
- `python manage.py migrate`
- `python manage.py seed_data` (maakt een gedicht, 3 taken en quizvragen aan)

4) Maak een admin-gebruiker
- `python manage.py createsuperuser`

5) Start de server
- `python manage.py runserver`
- Ga naar http://127.0.0.1:8000
- Login met een account.

## Beheer

- Admin-omgeving: http://127.0.0.1:8000/admin
- Daar kun je:
  - Poem: Het gedicht beheren.
  - Task: De 3 games beheren (Sudoku, Wordle, Weetjes). Je kunt hier het cijfer instellen dat de speler krijgt na het voltooien.
  - QuizQuestion: De vragen voor de Weetjes-ronde aanpassen.
  - PlayerProgress: Voortgang van spelers inzien of resetten.

## Spelverloop

- Home: Toont het gedicht en 3 kaarten (Sudoku, Woordle, Weetjes).
- De speler kiest zelf de volgorde.
- Na het succesvol afronden van een spel:
  - Keert de speler terug naar Home met een succesmelding.
  - De kaart op Home toont nu het verdiende cijfer en de knop is uitgeschakeld.
- Als alle drie de spellen gehaald zijn, verschijnt de volledige 3-cijferige code op de homepage.

Veel plezier met je Surprise!
