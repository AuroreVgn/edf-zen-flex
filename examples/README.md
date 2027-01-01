# Exemple de tableau de bord natif

Ces fichiers fournissent un exemple **facultatif** de tableau de bord YAML utilisant uniquement des cartes natives de Home Assistant. Ils ne remplacent pas la carte Lovelace intégrée à l’intégration.

## Installation

1. Installer l’intégration avec les correctifs de cette PR, notamment le capteur `sensor.edf_zen_flex_jours_sobriete_depuis_le_1er_janvier` ajouté dans `sensor.py`. Ce capteur expose le calcul upstream existant `sobriete_confirmed_minimum`.
2. Copier `edf-zen-flex-dashboard.yaml` vers `dashboards/edf-zen-flex.yaml` dans le répertoire de configuration Home Assistant.
3. Fusionner le bloc de `edf-zen-flex-lovelace.yaml` dans la configuration Lovelace existante, sans remplacer les autres tableaux de bord.
4. Recharger le tableau de bord YAML, ou redémarrer Home Assistant si la configuration Lovelace a été modifiée.

Les entités référencées sont fournies par l’intégration et par cette PR. Aucun helper ou compteur créé manuellement n’est requis.
