import pandas as pd
import re

df_raw = pd.read_csv("cyber_threat_intel_dataset_RAW.csv")

# Domain-specific typo
domain_typo_dict = {
    "nistagram": "instagram",
    "instagaram": "instagram",
    "cybersecurty": "cybersecurity",
    "securty": "security",
    "recconaissance": "reconnaissance",
    "privlege": "privilege",
    "mithigation": "mitigation",
    "attaack": "attack",
    "vulnrebility": "vulnerability",
    "acess": "access",
    "phising": "phishing",
}

# clean text
def clean_text(text):
    if pd.isna(text):
        return ""
    
    text = text.lower()  # Lowercase
    text = text.replace("\n", " ")  # hilangkn line
    text = re.sub(r'\s+', ' ', text)  # hilangkan extra spaces

    text = re.sub(r'\s?([,;:.!?])\s?', r'\1 ', text).strip()

    for typo, correction in domain_typo_dict.items():
        text = re.sub(rf"\b{typo}\b", correction, text)

    return text.strip()

for col in df_raw.select_dtypes(include='object').columns:
    df_raw[col] = df_raw[col].apply(clean_text)

df_raw.to_csv("cyber_threat_intel_datasett.csv", index=False)

print("🚀 Selesai! Data bersih & tetap mirip aslinya → cyber_threat_intel_datasett.csv")
