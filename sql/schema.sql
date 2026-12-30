-- Script de création : 3 tables liées par des clés étrangères
--   entreprises (1) --- (n) modeles (1) --- (n) tarifs

DROP TABLE IF EXISTS tarifs;
DROP TABLE IF EXISTS modeles;
DROP TABLE IF EXISTS entreprises;

CREATE TABLE entreprises (
    id                INTEGER PRIMARY KEY,
    nom               TEXT NOT NULL UNIQUE,
    pays              TEXT NOT NULL,
    ville             TEXT NOT NULL,              -- ville du siège
    date_creation     TEXT NOT NULL,              -- format AAAA-MM-JJ
    pdg               TEXT NOT NULL,
    source_url        TEXT NOT NULL,
    date_consultation TEXT NOT NULL
);

CREATE TABLE modeles (
    id                INTEGER PRIMARY KEY,
    entreprise_id     INTEGER NOT NULL,
    nom               TEXT NOT NULL UNIQUE,
    date_sortie       TEXT NOT NULL,              -- format AAAA-MM-JJ
    contexte_tokens   INTEGER NOT NULL CHECK (contexte_tokens > 0),
    poids_ouverts     INTEGER NOT NULL CHECK (poids_ouverts IN (0, 1)),   -- 1 = oui, 0 = non
    statut            TEXT NOT NULL CHECK (statut IN ('actif', 'preview', 'deprecie')),
    source_url        TEXT NOT NULL,              -- page des caractéristiques
    source_date_url   TEXT NOT NULL,              -- page de la date de sortie
    date_consultation TEXT NOT NULL,
    FOREIGN KEY (entreprise_id) REFERENCES entreprises (id)
);

-- Prix de l'API en dollars pour 1 million de tokens.
-- Chaque modèle a un seul tarif 'standard', et parfois un tarif supplémentaire.
CREATE TABLE tarifs (
    id                INTEGER PRIMARY KEY,
    modele_id         INTEGER NOT NULL,
    type_tarif        TEXT NOT NULL CHECK (type_tarif IN ('standard', 'contexte_long', 'heures_creuses')),
    prix_entree_usd   REAL NOT NULL CHECK (prix_entree_usd >= 0),
    prix_sortie_usd   REAL NOT NULL CHECK (prix_sortie_usd >= 0),
    source_url        TEXT NOT NULL,
    date_consultation TEXT NOT NULL,
    UNIQUE (modele_id, type_tarif),
    FOREIGN KEY (modele_id) REFERENCES modeles (id)
);
