# Schéma de données

Diagramme travaillé et corrigé dans [mermaid.live](https://mermaid.live/)

```mermaid
erDiagram
    APPRENANT ||--o{ APPRENANT_LANGUE : "apprend"
    LANGUE ||--o{ APPRENANT_LANGUE : "est apprise par"
    LANGUE ||--o{ RESSOURCE : "est la langue de"
    APPRENANT ||--o{ APPRENANT_RESSOURCE : "a dans sa bibliothèque"
    RESSOURCE ||--o{ APPRENANT_RESSOURCE : "est ajoutée dans une bibliothèque"
    APPRENANT_RESSOURCE ||--o{ SEANCE : "est consommée pendant"
    APPRENANT_LANGUE ||--o{ NIVEAU_APPRENANT : "évolue selon"
    CHAINE |o--o{ RESSOURCE : "publie"
    APPRENANT ||--o{ CHAINE_FAVORITE : "enregistre"
    CHAINE ||--o{ CHAINE_FAVORITE : "est enregistrée comme"

    APPRENANT {
        int id PK
        string courriel UK "NOT NULL, sert à la connexion, privé"
        string pseudo UK "NOT NULL, nom public"
        string mot_de_passe "NOT NULL, haché par Django"
        datetime date_creation "NOT NULL"
    }
    LANGUE {
        int id PK
        string code UK "facultatif, ISO 639 (fr, es, de)"
        string nom UK "NOT NULL"
        string drapeau "facultatif, chemin de l'image"
    }
    APPRENANT_LANGUE {
        int id PK
        int apprenant_id FK "NOT NULL, paire unique avec langue_id"
        int langue_id FK "NOT NULL"
    }
    RESSOURCE {
        int id PK
        string titre "NOT NULL"
        string type "NOT NULL, vidéo, balado, livre ou autre"
        string lien UK "facultatif"
        int duree_minutes "facultatif"
        int langue_id FK "NOT NULL"
        int chaine_id FK "facultatif"
    }
    APPRENANT_RESSOURCE {
        int id PK
        int apprenant_id FK "NOT NULL, paire unique avec ressource_id"
        int ressource_id FK "NOT NULL"
        datetime date_ajout "NOT NULL"
        int appreciation "facultatif, 1 à 5"
        int difficulte "facultatif, 1 à 7"
        int niveau_evaluation "facultatif, 1 à 7"
    }
    SEANCE {
        int id PK
        int apprenant_ressource_id FK "NOT NULL"
        date date_seance "NOT NULL"
        int duree_minutes "NOT NULL, plus grand que 0"
    }
    NIVEAU_APPRENANT {
        int id PK
        int apprenant_langue_id FK "NOT NULL"
        int niveau "NOT NULL, 1 à 7"
        datetime date_changement "NOT NULL"
    }
    CHAINE {
        int id PK
        string nom "NOT NULL"
        string lien UK "facultatif"
    }
    CHAINE_FAVORITE {
        int id PK
        int apprenant_id FK "NOT NULL, paire unique avec chaine_id"
        int chaine_id FK "NOT NULL"
    }
```
