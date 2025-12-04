# Module 1
# Ce module gérera l'extraction des données
import oracledb
import pandas as pd
import os

import oracledb
import pandas as pd
import os

DB_CONFIG = {
    "user": "system",           # On utilise SYSTEM comme demandé
    "password": "Kamouss@123",  # Votre mot de passe défini dans Docker
    "dsn": "localhost:1521/FREEPDB1"
}

class OracleExtractor:
    def __init__(self):
        print(f"🔌 Connexion à {DB_CONFIG['dsn']} en tant que {DB_CONFIG['user']}...")
        try:
            # Connexion standard (pas besoin de mode=SYSDBA pour SYSTEM)
            self.conn = oracledb.connect(**DB_CONFIG)
            print("✅ Connexion réussie à Oracle Docker !")
            
            os.makedirs("data/raw", exist_ok=True)
            
        except oracledb.Error as e:
            print(f"❌ Erreur critique de connexion : {e}")
            print("💡 Conseil : Vérifiez que le conteneur Docker tourne toujours.")
            self.conn = None

    def extract_audit_logs(self):
        """Récupère les logs d'audit (Source: Module 1)"""
        if not self.conn: return
        
        print("📥 Extraction des logs d'audit...")
        # On essaie d'abord la vue unifiée des logs d'audit
        query = """
        SELECT timestamp, db_user, action_name, return_code 
        FROM UNIFIED_AUDIT_TRAIL 
        WHERE ROWNUM <= 50
        """
        
        try:
            df = pd.read_sql(query, self.conn)
            if df.empty:
                 # Fallback si la table unifiée est vide (souvent le cas sur une DB neuve)
                 print("   ⚠️ Logs vides, tentative sur une vue système standard...")
                 query = "SELECT username, created, account_status FROM dba_users WHERE ROWNUM <= 10"
                 df = pd.read_sql(query, self.conn)
                 
            output_path = "data/raw/audit_logs.csv"
            df.to_csv(output_path, index=False)
            print(f"   📄 Données extraites : {output_path}")
        except Exception as e:
            print(f"   ⚠️ Erreur extraction SQL : {e}")
    
    def get_security_snapshot(self):
        """
        Module 4 : Récupère les données brutes pour l'audit.
        Retourne une liste de dictionnaires (convertible en JSON).
        """
        if not self.conn: return []
        
        print("🔍 Scan des configurations de sécurité (DBA_USERS)...")
        # On récupère les utilisateurs, leur statut et leur profil
        query = """
        SELECT username, account_status, profile, authentication_type 
        FROM dba_users 
        WHERE username IN ('SYSTEM', 'SYS', 'ANONYMOUS', 'HR') 
           OR account_status = 'OPEN'
        FETCH FIRST 20 ROWS ONLY
        """
        
        try:
            cursor = self.conn.cursor()
            cursor.execute(query)
            columns = [col[0] for col in cursor.description]
            results = []
            for row in cursor:
                results.append(dict(zip(columns, row)))
            
            cursor.close()
            return results
        except Exception as e:
            print(f"⚠️ Erreur scan sécurité : {e}")
            return []
    

    def get_execution_plan(self, sql_query):
        """
        Module 5 : Génère et récupère le plan d'exécution d'une requête.
        """
        if not self.conn: return None
        
        print(f"🔍 Génération du plan d'exécution pour : {sql_query[:50]}...")
        
        cursor = self.conn.cursor()
        try:
            # 1. On demande à Oracle de calculer le plan (sans exécuter la requête)
            explain_stmt = f"EXPLAIN PLAN FOR {sql_query}"
            cursor.execute(explain_stmt)
            
            # 2. On récupère le plan formaté sous forme de texte tableau
            # DBMS_XPLAN.DISPLAY est une fonction Oracle native magique pour ça
            cursor.execute("SELECT * FROM TABLE(DBMS_XPLAN.DISPLAY)")
            
            rows = cursor.fetchall()
            # On assemble les lignes pour en faire un seul bloc de texte
            plan_text = "\n".join([row[0] for row in rows])
            
            return plan_text
            
        except oracledb.Error as e:
            print(f"⚠️ Erreur récupération plan : {e}")
            return None
        finally:
            cursor.close()

    def get_slow_queries(self, limit=3):
        """
        Module 5 (Vrai) : Récupère les requêtes les plus gourmandes depuis la mémoire Oracle.
        Cible : V$SQL ou V$SQLSTAT
        """
        if not self.conn: return []
        
        print("🕵️  Scan de la mémoire Oracle (V$SQL) pour trouver les requêtes lentes...")
        
        # On cherche les requêtes (non-système) qui ont consommé le plus de temps
        # On exclut les requêtes du système lui-même (LIKE '%v$sql%')
        query = """
        SELECT sql_id, sql_text, elapsed_time, cpu_time 
        FROM v$sql 
        WHERE sql_text LIKE '%SALES_DATA%' 
          AND sql_text NOT LIKE '%v$sql%'  
          AND sql_text NOT LIKE '%EXPLAIN PLAN%' 
        ORDER BY elapsed_time DESC 
        FETCH FIRST :limit_rows ROWS ONLY
        """
        
        try:
            cursor = self.conn.cursor()
            cursor.execute(query, limit_rows=limit)
            
            # On retourne une liste de dictionnaires propre
            columns = [col[0].lower() for col in cursor.description]
            slow_queries = []
            for row in cursor:
                slow_queries.append(dict(zip(columns, row)))
            
            return slow_queries
        except oracledb.Error as e:
            print(f"⚠️ Erreur récupération requêtes lentes : {e}")
            return []

    def close(self):
        if self.conn:
            self.conn.close()
            print("🔌 Connexion fermée.")

if __name__ == "__main__":
    extractor = OracleExtractor()
    extractor.extract_audit_logs()
    extractor.close()