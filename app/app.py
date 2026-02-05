from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://bookshelf_user:bookshelf_pass@db:5432/bookshelf_db"
)

app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URL
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# MODELI

class Uzytkownik(db.Model):
    __tablename__ = "uzytkownicy"

    id = db.Column(db.Integer, primary_key=True)
    imie = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    wypozyczenia = db.relationship(
        "Wypozyczenie",
        back_populates="uzytkownik",
        cascade="all, delete-orphan"
    )


class Ksiazka(db.Model):
    __tablename__ = "ksiazki"

    id = db.Column(db.Integer, primary_key=True)
    tytul = db.Column(db.String(200), nullable=False)
    autor = db.Column(db.String(120), nullable=False)
    rok = db.Column(db.Integer, nullable=True)

    wypozyczenia = db.relationship(
        "Wypozyczenie",
        back_populates="ksiazka",
        cascade="all, delete-orphan"
    )


class Wypozyczenie(db.Model):
    __tablename__ = "wypozyczenia"

    id = db.Column(db.Integer, primary_key=True)
    uzytkownik_id = db.Column(db.Integer, db.ForeignKey("uzytkownicy.id"), nullable=False)
    ksiazka_id = db.Column(db.Integer, db.ForeignKey("ksiazki.id"), nullable=False)
    zwrocona = db.Column(db.Boolean, default=False)

    uzytkownik = db.relationship("Uzytkownik", back_populates="wypozyczenia")
    ksiazka = db.relationship("Ksiazka", back_populates="wypozyczenia")


with app.app_context():
    db.create_all()


# STRONA GŁÓWNA

@app.route("/")
def index():
    liczba_uzytkownikow = Uzytkownik.query.count()
    liczba_ksiazek = Ksiazka.query.count()
    liczba_wypozyczen = Wypozyczenie.query.count()
    aktywne_wypozyczenia = Wypozyczenie.query.filter_by(zwrocona=False).count()

    return render_template(
        "index.html",
        liczba_uzytkownikow=liczba_uzytkownikow,
        liczba_ksiazek=liczba_ksiazek,
        liczba_wypozyczen=liczba_wypozyczen,
        aktywne_wypozyczenia=aktywne_wypozyczenia
    )


# FUNKCJONALNOŚĆ 1 – CRUD UŻYTKOWNIKÓW

@app.route("/uzytkownicy")
def lista_uzytkownikow():
    lista = Uzytkownik.query.order_by(Uzytkownik.id).all()
    return render_template("uzytkownicy.html", uzytkownicy=lista)


@app.route("/uzytkownicy/dodaj", methods=["GET", "POST"])
def dodaj_uzytkownika():
    if request.method == "POST":
        imie = request.form.get("imie")
        email = request.form.get("email")

        if not imie or not email:
            return render_template("uzytkownik_form.html", blad="Wszystkie pola są wymagane!")

        nowy = Uzytkownik(imie=imie, email=email)
        db.session.add(nowy)
        db.session.commit()
        return redirect(url_for("lista_uzytkownikow"))

    return render_template("uzytkownik_form.html")


@app.route("/uzytkownicy/<int:id>/edytuj", methods=["GET", "POST"])
def edytuj_uzytkownika(id):
    uzytkownik = Uzytkownik.query.get_or_404(id)

    if request.method == "POST":
        uzytkownik.imie = request.form.get("imie")
        uzytkownik.email = request.form.get("email")

        db.session.commit()
        return redirect(url_for("lista_uzytkownikow"))

    return render_template("uzytkownik_form.html", uzytkownik=uzytkownik)


@app.route("/uzytkownicy/<int:id>/usun", methods=["POST"])
def usun_uzytkownika(id):
    uzytkownik = Uzytkownik.query.get_or_404(id)
    db.session.delete(uzytkownik)
    db.session.commit()
    return redirect(url_for("lista_uzytkownikow"))


# FUNKCJONALNOŚĆ 2 – CRUD KSIĄŻEK

@app.route("/ksiazki")
def lista_ksiazek():
    lista = Ksiazka.query.order_by(Ksiazka.id).all()
    return render_template("ksiazki.html", ksiazki=lista)


@app.route("/ksiazki/dodaj", methods=["GET", "POST"])
def dodaj_ksiazke():
    if request.method == "POST":
        tytul = request.form.get("tytul")
        autor = request.form.get("autor")
        rok = request.form.get("rok") or None

        if not tytul or not autor:
            return render_template("ksiazka_form.html", blad="Tytuł i autor są wymagane!")

        ksiazka = Ksiazka(tytul=tytul, autor=autor, rok=rok)
        db.session.add(ksiazka)
        db.session.commit()
        return redirect(url_for("lista_ksiazek"))

    return render_template("ksiazka_form.html")


@app.route("/ksiazki/<int:id>/edytuj", methods=["GET", "POST"])
def edytuj_ksiazke(id):
    ksiazka = Ksiazka.query.get_or_404(id)

    if request.method == "POST":
        ksiazka.tytul = request.form.get("tytul")
        ksiazka.autor = request.form.get("autor")
        rok = request.form.get("rok")
        ksiazka.rok = int(rok) if rok else None

        db.session.commit()
        return redirect(url_for("lista_ksiazek"))

    return render_template("ksiazka_form.html", ksiazka=ksiazka)


@app.route("/ksiazki/<int:id>/usun", methods=["POST"])
def usun_ksiazke(id):
    ksiazka = Ksiazka.query.get_or_404(id)
    db.session.delete(ksiazka)
    db.session.commit()
    return redirect(url_for("lista_ksiazek"))


# FUNKCJONALNOŚĆ 3 – CRUD WYPOŻYCZEŃ


@app.route("/wypozyczenia")
def lista_wypozyczen():
    wypozyczenia = Wypozyczenie.query.order_by(Wypozyczenie.id).all()
    uzytkownicy = Uzytkownik.query.order_by(Uzytkownik.imie).all()
    ksiazki = Ksiazka.query.order_by(Ksiazka.tytul).all()

    return render_template(
        "wypozyczenia.html",
        wypozyczenia=wypozyczenia,
        uzytkownicy=uzytkownicy,
        ksiazki=ksiazki
    )


@app.route("/wypozyczenia/dodaj", methods=["GET", "POST"])
def dodaj_wypozyczenie():
    uzytkownicy = Uzytkownik.query.all()
    ksiazki = Ksiazka.query.all()

    if request.method == "POST":
        u_id = request.form.get("uzytkownik_id")
        k_id = request.form.get("ksiazka_id")

        if not u_id or not k_id:
            return render_template(
                "wypozyczenie_form.html",
                uzytkownicy=uzytkownicy,
                ksiazki=ksiazki,
                blad="Wybierz użytkownika i książkę!"
            )

        wyp = Wypozyczenie(uzytkownik_id=u_id, ksiazka_id=k_id)
        db.session.add(wyp)
        db.session.commit()
        return redirect(url_for("lista_wypozyczen"))

    return render_template("wypozyczenie_form.html", uzytkownicy=uzytkownicy, ksiazki=ksiazki)


@app.route("/wypozyczenia/<int:id>/zwroc", methods=["POST"])
def zwroc_ksiazke(id):
    wyp = Wypozyczenie.query.get_or_404(id)
    wyp.zwrocona = True
    db.session.commit()
    return redirect(url_for("lista_wypozyczen"))


@app.route("/wypozyczenia/<int:id>/usun", methods=["POST"])
def usun_wypozyczenie(id):
    wyp = Wypozyczenie.query.get_or_404(id)
    db.session.delete(wyp)
    db.session.commit()
    return redirect(url_for("lista_wypozyczen"))


# Start lokalny
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
