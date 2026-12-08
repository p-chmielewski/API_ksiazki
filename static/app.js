async function wczytajListe() {
    try {
        const odpowiedz = await fetch("/api/ksiazki");
        const dane = await odpowiedz.json();
        document.getElementById("lista").textContent = JSON.stringify(dane, null, 2);
    } catch (error) {
        document.getElementById("lista").textContent = "Błąd pobierania danych: " + error;
    }
}

wczytajListe();