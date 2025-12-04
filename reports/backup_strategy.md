# 🛡️ Stratégie de Sauvegarde Oracle

```json
{
  "strategy_name": "Sauvegarde Oracle Incrémentale Hebdomadaire avec Récupération 30 Jours",
  "frequency": {
    "full": "Dimanche (BACKUP DATABASE PLUS ARCHIVELOG)",
    "incremental": "Lundi à Samedi (BACKUP INCREMENTAL LEVEL 1 DATABASE PLUS ARCHIVELOG)"
  },
  "rman_script": {
    "full_backup": "RUN {\n  ALLOCATE CHANNEL c1 DEVICE TYPE DISK;\n  BACKUP AS COMPRESSED BACKUPSET DATABASE PLUS ARCHIVELOG;\n  DELETE NOPROMPT OBSOLETE;\n}",
    "incremental_backup": "RUN {\n  ALLOCATE CHANNEL c1 DEVICE TYPE DISK;\n  BACKUP INCREMENTAL LEVEL 1 DATABASE PLUS ARCHIVELOG;\n}"
  },
  "estimated_storage": "Environ 1.5 TB (500GB Full + 200GB incrémental * 5 jours + marge pour les archivelogs et la compression).  Cette valeur est une estimation et doit être surveillée et ajustée.",
  "justification": "Cette stratégie répond aux exigences du client de la manière suivante :\n\n*   **RPO (15 minutes) :**  Le mode ARCHIVELOG (activé par 'PLUS ARCHIVELOG' dans les scripts RMAN) permet la récupération jusqu'au point dans le temps, assurant un RPO de 15 minutes si les archivelogs sont correctement sauvegardés et gérés (ce qui est implicite avec 'PLUS ARCHIVELOG'). En utilisant BACKUP AS COMPRESSED BACKUPSET, on minimise la taille des backups et donc on optimise le temps pour la récupération en cas de besoin.\n*   **RTO (2 heures) :** Les sauvegardes complètes hebdomadaires combinées aux sauvegardes incrémentales quotidiennes fournissent une base pour une restauration rapide. Le temps de restauration est minimisé grâce à la stratégie incrémentale, car seuls les blocs modifiés doivent être restaurés en plus de la sauvegarde complète la plus récente.\n*   **Budget (Moyen) :** L'utilisation de sauvegardes incrémentales réduit l'espace de stockage requis par rapport à des sauvegardes complètes quotidiennes, ce qui permet de respecter le budget alloué.\n*   **Compliance (30 jours) :**  Pour assurer la rétention de 30 jours, configurez RMAN avec la commande : 'CONFIGURE RETENTION POLICY TO RECOVERY WINDOW OF 30 DAYS;'.  Cette commande (à ajouter au script RMAN initial) s'assure que les sauvegardes nécessaires à la récupération de la base de données dans les 30 derniers jours sont conservées. La commande 'DELETE NOPROMPT OBSOLETE;' permet de supprimer les sauvegardes qui ne sont plus nécessaires pour respecter cette politique de rétention.\n* Il est IMPÉRATIF d'ajouter la commande `CONFIGURE RETENTION POLICY TO RECOVERY WINDOW OF 30 DAYS;` dans la configuration RMAN pour assurer la conformité de la rétention des données, et de surveiller l'espace disque régulièrement."
}
```