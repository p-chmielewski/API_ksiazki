import matplotlib.pyplot as plt
from router import RegexRouter
from http_types import HttpMethod, RouteNotFoundError


def run_benchmark():
    variant_name = "regex"
    route_counts = [10, 50, 100, 300, 600]
    avg_operations = []

    # Zestaw zapytań testowych sprawdzanych dla każdego rozmiaru routera
    test_queries = [
        "/api/zasob/0",
        "/api/zasob/25",
        "/api/zasob/50/detal",
        "/api/inne/100"
    ]

    for count in route_counts:
        router = RegexRouter()

        # Rejestracja N tras ze stałym odsetkiem tras dynamicznych (co 4. trasa ma <id>)
        for i in range(count):
            if i % 4 == 0:
                path = f"/api/zasob/{i}/<id>"
            else:
                path = f"/api/zasob/{i}"
            router.add_route(path, HttpMethod.GET, lambda req: None, f"route_{i}")

        # Dodanie kilku stałych zapytań testowych do puli
        router.add_route("/api/inne/100", HttpMethod.GET, lambda req: None, "inne")

        # Pomiar licznika operacji
        total_ops = 0
        iterations = 20

        for _ in range(iterations):
            for q_path in test_queries:
                # Pobieramy stan licznika przed i po dopasowaniu (używamy poprawnej nazwy: probki_regex)
                before = getattr(router, "probki_regex", 0)
                try:
                    router.match("GET", q_path)
                except RouteNotFoundError:
                    pass
                after = getattr(router, "probki_regex", 0)
                total_ops += (after - before)

        # Średnia wartość licznika operacji na zapytanie
        sr_ops = total_ops / (len(test_queries) * iterations)
        avg_operations.append(sr_ops)

        print(f"Wariant: {variant_name} | tras={count} -> probki_regex_sr={sr_ops:.1f}")

    # Rysowanie wykresu w matplotlib
    plt.figure(figsize=(8, 5))
    plt.plot(route_counts, avg_operations, marker='o', linestyle='-', color='b', label='Średnia liczba operacji')
    plt.title(f"Skalowanie routingu – Wariant: {variant_name.upper()}")
    plt.xlabel("Liczba zarejestrowanych tras")
    plt.ylabel("Średnia liczba operacji algorytmu")
    plt.grid(True)
    plt.legend()

    # Zapis wykresu do pliku
    output_filename = "routing_skalowanie.png"
    plt.savefig(output_filename, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"Zapisano wykres: {output_filename}")


if __name__ == "__main__":
    run_benchmark()