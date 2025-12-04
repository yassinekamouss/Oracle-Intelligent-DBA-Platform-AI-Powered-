import oracledb
import time
import random
from data_extractor import DB_CONFIG

def simulate_app_activity():
    print("🚦 Simulation d'activité utilisateur en cours...")
    
    try:
        conn = oracledb.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # 1. On lance la requête lente plusieurs fois (pour qu'Oracle la remarque)
        # On change un peu la requête à chaque fois pour voir si l'IA suit
        for i in range(5):
            product_id = random.randint(100, 200)
            print(f"   👤 Utilisateur cherche le produit {product_id}...")
            
            # Requête SANS index (Lente !)
            cursor.execute(f"SELECT * FROM sales_data WHERE product_id = {product_id}")
            
            # Petite pause pour simuler un vrai comportement
            time.sleep(0.5)
            
        conn.close()
        print("✅ Trafic généré. Les statistiques Oracle (V$SQL) sont à jour.")
        
    except Exception as e:
        print(f"❌ Erreur simulation : {e}")

if __name__ == "__main__":
    simulate_app_activity()