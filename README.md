# Katalog PL
Katalog żywności z polskiego rynku oraz uzupełniające wpisy marek i sieci handlowych, także zagraniczne. Dane od społeczności mogą zawierać błędy. Sprawdź wartości na etykiecie.

Źródła: [Open Food Facts](https://world.openfoodfacts.org/data), [Open Prices](https://huggingface.co/datasets/openfoodfacts/open-prices), © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). Zmodyfikowana baza na [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Skrypty udostępniono na CC0 1.0.

[Pobierz SQLite](../../releases/latest/download/ProduktyPL.sqlite). Aktualizacja raz w tygodniu. Filtrujemy kody, makro i wartości energetyczne. Kolumna polska oznacza 2 dla kraju sprzedaży PL lub ceny z Polski, 1 dla pozostałych kodów z prefiksem 590, 3 dla przypuszczalnych powiązań z Polską, 4 dla dodatkowych produktów sieci bez potwierdzonej sprzedaży w Polsce. Kod i nazwa sieci nie potwierdzają pochodzenia towaru.

## Dodatkowy katalog bez kodów
Zywnosc.sqlite jest oddzielnym zbiorem. Źródłem produktów podstawowych i amerykańskich dań jest [USDA FoodData Central SR Legacy](https://fdc.nal.usda.gov/data-documentation.html) (CC0). Część nazw przetłumaczono automatycznie modelem Argos EN–PL. Oryginał pozostaje dostępny do porównania. Dane mogą różnić się od aktualnych receptur.

Wybrane wartości porcji pochodzą z tabel [KFC Polska](https://amrestcdn.azureedge.net/kfc-web-ordering/KFC/TOU/KFC_wartosci_odzywcze_23_11_2026.pdf), [Burger King Polska](https://sawepecomcdn.blob.core.windows.net/bk-web-ordering/BK_PL/alergeny/tabela_wartosci_odzywcze_19_04_2023.pdf), [Subway](https://mysubway.sk/pdf/pl/nutrition.pdf) i [McDonald’s Polska](https://cdn.mcdonalds.pl/uploads/20251029152211/352978-tabela-wo-8-11-2023-mop.pdf). Daty przy pozycjach są datami tabel referencyjnych. Parser sprawdza znane pozycje i układy kolumn. Przy braku zgodności używa wersji referencyjnej. Zmiany adresów, nietypowe wartości, nowe produkty i McDonald’s wymagają osobnej weryfikacji. Nie jest to bieżące menu sieci.

## Surowe składniki
[Matvaretabellen 2026](https://www.matvaretabellen.no). Norwegian Food Safety Authority. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Wybrano surowe składniki, przetłumaczono nazwy i zmieniono format. Wartości dotyczą 100 g jadalnej części. Co tydzień odświeżamy dane z API. Przy braku odpowiedzi lub zmianie identyfikacji składnika generator korzysta z zestawu referencyjnego.
