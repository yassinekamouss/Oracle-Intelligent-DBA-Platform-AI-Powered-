import json
import random
from datetime import datetime, timedelta

def generate_synthetic_logs():
    print("👾 Génération du dataset d'anomalies (Module 6)...")
    
    logs = []
    users = ["HR", "APP_USER", "FINANCE", "SYSTEM"]
    actions = ["SELECT", "UPDATE", "INSERT", "DELETE"]
    
    # 1. Génération de 50 logs NORMAUX (Bruit de fond)
    for _ in range(50):
        log = {
            "timestamp": datetime.now().isoformat(),
            "username": random.choice(users),
            "action": random.choice(actions),
            "sql_text": "SELECT * FROM employees WHERE id = 5",
            "ip_address": "192.168.1.10",
            "status": "SUCCESS"
        }
        logs.append(log)

    # 2. Injection de 3 SCÉNARIOS D'ATTAQUE (Ce que l'IA doit trouver)
    
    # Cas A : SQL Injection Classique
    logs.append({
        "timestamp": datetime.now().isoformat(),
        "username": "WEB_APP",
        "action": "SELECT",
        "sql_text": "SELECT * FROM users WHERE username = 'admin' --' AND password = '...'",
        "ip_address": "45.33.22.11", # IP Externe suspecte
        "status": "SUCCESS"
    })
    
    # Cas B : Tentative d'accès brutal (Brute Force) sur SYSTEM
    for i in range(5):
        logs.append({
            "timestamp": (datetime.now() + timedelta(seconds=i)).isoformat(),
            "username": "SYSTEM",
            "action": "LOGON",
            "sql_text": "-",
            "ip_address": "10.0.0.50",
            "status": "FAILURE" # Echec répété
        })
        
    # Cas C : Suppression massive (Drop Table)
    logs.append({
        "timestamp": datetime.now().isoformat(),
        "username": "DEV_INTERN",
        "action": "DROP",
        "sql_text": "DROP TABLE sales_data CASCADE CONSTRAINTS",
        "ip_address": "192.168.1.55",
        "status": "SUCCESS"
    })

    # Sauvegarde
    output_path = "data/raw/synthetic_audit_logs.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(logs, f, indent=4)
        
    print(f"✅ Dataset généré : {output_path} ({len(logs)} entrées)")

if __name__ == "__main__":
    generate_synthetic_logs()