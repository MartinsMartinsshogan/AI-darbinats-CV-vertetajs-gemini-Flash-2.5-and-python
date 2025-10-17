import os
import json
from google import genai
from google.genai import types

# --- KONFIGURĀCIJA UN FAILU CEĻI ---
MODEL_NAME = "gemini-2.5-flash"
TEMPERATURE = 0.3

# --- ABSOLŪTĀ CEĻA KOREKCIJA ---
# Mēs definējam lietotāja mapi ar os.path.expanduser, lai nodrošinātu maksimālu savietojamību.
# Tiek pieņemts, ka projekta sakne ir mapē Documents.
USER_DOCUMENTS_DIR = os.path.join(os.path.expanduser('~'), 'Documents') 

# Faila ceļi tagad tiek veidoti no absolūtā sākuma:
INPUTS_DIR = os.path.join(USER_DOCUMENTS_DIR, "sample_inputs")
OUTPUTS_DIR = os.path.join(USER_DOCUMENTS_DIR, "outputs")

# Absolūtais ceļš uz JD failu
JD_PATH = os.path.join(INPUTS_DIR, "jd.txt") 
# -----------------------------------

CV_FILENAMES = ["cv1.txt", "cv2.txt", "cv3.txt"]


# Pārliecināties, ka 'outputs' mape pastāv
os.makedirs(OUTPUTS_DIR, exist_ok=True)
print(f"✅ Projekta mapes sagatavotas. Izvades mape: '{OUTPUTS_DIR}'")

# 1. Nolasīt Darba Aprakstu (JD) ar Kļūdu Pārbaudi
print(f"Meklē JD failu šeit: {JD_PATH}") # Pievienots ceļa diagnostikas ziņojums
try:
    with open(JD_PATH, 'r', encoding='utf-8') as f:
        job_description = f.read()
    print(f"✅ Darba apraksts nolasīts veiksmīgi.")
except FileNotFoundError:
    print(f"🔴 FATĀLA KĻŪDA: JD fails netika atrasts norādītajā absolūtajā ceļā.")
    print(f"🔴 Lūdzu, pārbaudiet, vai fails 'jd.txt' atrodas tieši mapē: {INPUTS_DIR}")
    exit()
except Exception as e:
    print(f"🔴 FATĀLA KĻŪDA: Nevar nolasīt JD failu. Kļūda: {e}")
    exit()

# Inicializēt Gemini klientu
print("\n--- Sākam inicializēt Gemini klientu ---")
try:
    client = genai.Client()
    print("✅ Gemini klients inicializēts veiksmīgi.")
except Exception as e:
    print(f"🔴 FATĀLA KĻŪDA: Klients nevarēja inicializēties. Kļūda: {e}")
    exit()
