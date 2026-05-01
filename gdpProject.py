import pandas as pd
import numpy as np
import warnings
import ssl
import requests
from io import StringIO
import urllib3
ssl._create_default_https_context = ssl._create_unverified_context

# Ignorowanie ostrzeżeń
def warn(*args, **kwargs):
    pass
warnings.warn = warn
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 1. Pobieranie danych
URL="https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29"
response = requests.get(URL, verify=False, timeout=30)
response.raise_for_status()
tables = pd.read_html(StringIO(response.text))

# 2. Wybór tabeli (IMF) i odpowiednich kolumn/wierszy
df = tables[2].copy()
country_col = ('Country/Territory', 'Country/Territory')
imf_estimate_col = ('IMF[1][13]', 'Estimate')
df = df[[country_col, imf_estimate_col]].head(10)

# 3. Czyszczenie nazw i danych
df.columns = ['Country', 'GDP (Billion USD)']

# Upewniamy się, że dane są liczbami (usuwamy ewentualne przecinki)
df['GDP (Billion USD)'] = pd.to_numeric(df['GDP (Billion USD)'].astype(str).str.replace(',', ''), errors='coerce')

# 4. Przeliczenie z Million na Billion i zaokrąglenie
df['GDP (Billion USD)'] = np.round(df['GDP (Billion USD)'] / 1000, 2)

# 5. Zapis i podgląd
df.to_csv('./Largest_economies.csv', index=False)

print("--- SUKCES! ---")
print(df)