# ⚡ EDF Zen Flex

[![Release](https://img.shields.io/github/v/release/AuroreVgn/edf-zen-flex?label=release&style=flat-square)](https://github.com/AuroreVgn/edf-zen-flex/releases)
[![Licence MIT](https://img.shields.io/badge/licence-MIT-brightgreen?style=flat-square)](LICENSE)
[![HACS](https://img.shields.io/badge/HACS-Custom-41BDF5?style=flat-square)](https://www.hacs.xyz/)
[![Maintainer](https://img.shields.io/badge/maintainer-%40AuroreVgn-0078D7?style=flat-square)](https://github.com/AuroreVgn)
[![Ko--fi](https://img.shields.io/badge/Ko--fi-Soutenir-FF5E5B?logo=kofi&logoColor=white&style=flat-square)](https://ko-fi.com/aurorevgn)

Intégration personnalisée **Home Assistant** dédiée à l'offre d'électricité **EDF Zen Flex** : consultation des journées Éco, Sobriété et Bonus, suivi annuel, tarifs heures pleines/heures creuses et surveillance des grilles tarifaires.

> [!IMPORTANT]
> Projet communautaire non officiel, indépendant d'EDF. Les prix publics proposés par EDF ne correspondent pas nécessairement aux tarifs de votre contrat. Vérifiez toujours votre facture ou vos conditions contractuelles.

## 🏠 Mes projets Home Assistant

[Découvrir mes projets Home Assistant](https://erra.me)

## ☕ Soutenir le projet

Si cette intégration vous est utile et que vous souhaitez soutenir son développement et sa maintenance :

<p>
  <a href="https://ko-fi.com/aurorevgn">
    <img src="https://storage.ko-fi.com/cdn/kofi4.png?v=3"
         alt="Support me on Ko-fi"
         height="45">
  </a>
</p>

## 📑 Sommaire

- [✨ Fonctionnalités](#toc-section-1)
- [📦 Installation](#toc-section-2)
- [⚙️ Configuration](#toc-section-3)
- [📊 Entités créées](#toc-section-4)
- [🤖 Exemples d'automatisation - jour sobriété](#toc-section-5)
- [🔔 Surveillance des tarifs EDF](#toc-section-6)
- [🧩 Carte Lovelace intégrée](#toc-section-7)
- [ℹ️ Fonctionnement et limites](#toc-section-8)
- [🤝 Signaler un problème](#toc-section-9)
- [📄 Licence](#toc-section-10)

<a name="toc-section-1"></a>

## ✨ Fonctionnalités

- Consultation des journées **aujourd'hui** et **demain** via le service public EDF, sans compte ni identifiants.
- Distinction des jours **Éco**, **Sobriété** et **Bonus**.
- Historique local des journées récupérées, conservé après redémarrage.
- Décompte annuel des journées connues, Éco, Sobriété et Bonus, avec indication de fiabilité et des jours manquants.
- Capteur dédié au cumul minimal des jours Sobriété confirmés depuis le 1er janvier, distinct du décompte annuel complet lorsque l'historique est incomplet.
- Exemple facultatif de tableau de bord YAML utilisant uniquement les cartes natives de Home Assistant, sans helper à créer manuellement.
- Saisie facultative d'un compteur initial pour les jours précédant l'installation.
- Quatre tarifs personnalisables : Éco HC/HP et Sobriété HC/HP.
- Calcul local de la période HP/HC et du prix du kWh en cours.
- Import facultatif de la grille publique EDF, **avec confirmation explicite**.
- Vérification quotidienne des tarifs EDF, notification persistante en cas de différence détectée, sans changement automatique des prix enregistrés.
- Capteurs de diagnostic relatifs aux tarifs et aux actualisations.
- Bouton d'actualisation manuelle.
- **Carte Lovelace EDF Zen Flex intégrée** : modes complet/compact, calendrier, tarifs et éditeur visuel, sans installation d'un second plugin.

<a name="toc-section-2"></a>

## 📦 Installation

### Option A — Marketplace / HACS (recommandé)

**EDF Zen Flex est en cours de référencement dans le catalogue HACS par défaut.** Tant que la [PR de référencement](https://github.com/hacs/default/pull/12366) n'est pas fusionnée, utilisez le dépôt personnalisé indiqué ci-dessous.

Une fois le référencement accepté :

1. Ouvrir **Paramètres → Marketplace** (Home Assistant 2026.11+) ou **HACS** sur les versions antérieures.
2. Rechercher **EDF Zen Flex** dans le catalogue.
3. Installer l'intégration, puis redémarrer Home Assistant si nécessaire.
4. Aller dans **Paramètres → Appareils et services → Ajouter une intégration** et rechercher **EDF Zen Flex**.

[![Ouvrir le dépôt dans HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=AuroreVgn&repository=edf-zen-flex&category=integration)

### Option B — Dépôt personnalisé (tant que le référencement est en attente)

1. Ouvrir **Marketplace / HACS → Dépôts personnalisés**.
2. Ajouter `https://github.com/AuroreVgn/edf-zen-flex` en catégorie **Intégration**.
3. Rechercher **EDF Zen Flex** et l'installer.
4. Redémarrer Home Assistant si nécessaire, puis configurer l'intégration.

### Option C — Installation manuelle

1. Télécharger la [dernière version](https://github.com/AuroreVgn/edf-zen-flex/releases).
2. Copier `custom_components/edf_zen_flex` dans `/config/custom_components/edf_zen_flex`.
3. Redémarrer Home Assistant et ajouter **EDF Zen Flex** dans **Paramètres → Appareils et services**.

<a name="toc-section-3"></a>

## ⚙️ Configuration

L'assistant de configuration comprend trois étapes.

### 1. Connexion et actualisation

L'intégration utilise un point d'accès public EDF, sans connexion à un espace client. La fréquence d'interrogation est configurable de **5 à 1 440 minutes** (30 minutes par défaut).

### 2. Tarifs du contrat

Renseigner ou vérifier les quatre prix **TTC en €/kWh**, la date d'application, la source de référence et les plages horaires d'heures creuses.

Les plages préremplies sont :

- 00:00–08:00
- 13:00–18:00
- 20:00–24:00

Le reste de la journée est considéré en heures pleines. Les calculs utilisent le fuseau **Europe/Paris**.

Les valeurs initiales sont des références à vérifier, **pas une garantie sur votre contrat**. La date de référence actuellement préremplie est le **15 septembre 2026**.

Pour importer la grille publique EDF, cocher l'option d'import puis vérifier les nouveaux montants affichés. La confirmation des tarifs est obligatoire pour activer le prix actuel du kWh.

### 3. Historique et compteurs initiaux

Si l'intégration est installée en cours d'année, vous pouvez indiquer, jusqu'à une date donnée, les totaux vérifiés des jours **Sobriété** et **Bonus** antérieurs à l'installation.

Vous pouvez consulter les journées passées sur le [calendrier EDF Zen Flex de Hello Watt](https://www.hellowatt.fr/calendrier-zen-flex-edf/).

Le compteur initial est propre à l'année civile et n'est pas reporté sur l'année suivante.

<a name="toc-section-4"></a>

## 📊 Entités créées

### Journées et suivi annuel

| Capteur | Rôle |
| --- | --- |
| Aujourd'hui | Type de journée EDF en cours |
| Demain | Type de journée annoncée pour le lendemain, si connue |
| Jours Éco observés | Jours Éco présents dans l'historique |
| Jours Sobriété observés | Jours Sobriété présents dans l'historique |
| Jours Bonus observés | Jours Bonus présents dans l'historique |
| Jours Sobriété depuis le 1er janvier | Cumul minimal des jours Sobriété confirmés depuis le début de l'année, incluant le compteur initial lorsqu'il est activé |
| Jours Sobriété consommés | Décompte annuel tenant compte du compteur initial, disponible lorsque l'historique permet un calcul fiable |
| Jours Sobriété restants | Solde par rapport au quota annuel de 20 jours, sous réserve de fiabilité |
| Jours Éco passés | Décompte calculé des journées passées |
| Jours Éco restants minimum | Estimation minimale selon les règles de calcul actuelles |
| Jours Bonus passés | Décompte des jours Bonus passés |
| Jours à compléter | Jours manquants dans l'historique |

Les journées **Éco**, **Sobriété** et **Bonus** sont trois catégories distinctes. Sur une année intégralement connue, leur somme correspond à **365 jours**, ou **366 lors d'une année bissextile**.

Un historique incomplet ne doit pas être interprété comme un décompte annuel définitif. Le capteur **Jours Sobriété depuis le 1er janvier** fournit alors un minimum fondé sur les journées confirmées et, le cas échéant, le compteur initial ; il ne compte pas les prévisions. Les jours Bonus futurs ne sont pas prédits.

### Tarifs et période courante

| Capteur | Rôle |
| --- | --- |
| Tarif Éco heures creuses | Prix contractuel TTC en €/kWh |
| Tarif Éco heures pleines | Prix contractuel TTC en €/kWh |
| Tarif Sobriété heures creuses | Prix contractuel TTC en €/kWh |
| Tarif Sobriété heures pleines | Prix contractuel TTC en €/kWh |
| Période tarifaire | Heures pleines ou heures creuses |
| Prix actuel du kWh | Prix applicable à la période en cours selon la journée connue et les tarifs confirmés |

Les icônes différencient les périodes HC et HP, ainsi que les jours Éco et Sobriété.

### Diagnostics

| Capteur | Signification |
| --- | --- |
| Jours connus | Nombre de journées connues dans l'historique |
| Fiabilité du décompte | État de complétude/cohérence de l'historique |
| Dernière actualisation | Dernière récupération EDF réussie |
| Date d'application des tarifs du contrat | Date saisie et confirmée pour votre contrat |
| Date de la dernière grille EDF publiée | Date de la grille publique identifiée lors d'une vérification réussie |
| Dernière vérification des tarifs EDF | Horodatage de la dernière vérification réussie |

La date des **tarifs du contrat** et celle de la **dernière grille publique EDF** sont volontairement séparées. La seconde peut rester inconnue tant qu'aucune vérification publique n'a abouti.

<a name="toc-section-5"></a>

## 🤖 Exemples d'automatisation - jour sobriété
### Passage en heures pleines
```yaml
alias: Chauffage – Éco en heures pleines sobriété
description: "Passage du chauffage en mode éco lors des heures pleines en jour sobriété"

triggers:
  - trigger: time
    at: "07:55:00"
  - trigger: time
    at: "17:55:00"

conditions:
  - condition: state
    entity_id: sensor.edf_zen_flex_aujourdhui
    state: "sobriete"

actions:
  - action: switch.turn_on
    target:
      entity_id: switch.chauffage_mode_eco

mode: single
```
Cette automatisation doit être adapté à votre installation et d'autres actions telles que des notifications peuvent être ajoutée.

### Passage en heures creuses
```yaml
alias: Chauffage – Normal en heures creuses sobriété
description: "Passage du chauffage en mode normal lors des heures creuses en jour sobriété"

triggers:
  - trigger: time
    at: "13:00:00"
  - trigger: time
    at: "20:00:00"

conditions:
  - condition: state
    entity_id: sensor.edf_zen_flex_aujourdhui
    state: "sobriete"

actions:
  - action: switch.turn_off
    target:
      entity_id: switch.chauffage_mode_eco

mode: single
```
Cette automatisation doit être adapté à votre installation et d'autres actions telles que des notifications peuvent être ajoutée.

<a name="toc-section-6"></a>

## 🔔 Surveillance des tarifs EDF

Une vérification est lancée au démarrage, puis chaque jour à **10 h, heure de Paris**. Si la grille publique détectée diffère des tarifs enregistrés, une notification persistante Home Assistant est créée.

**Aucun tarif contractuel n'est modifié automatiquement.** Pour appliquer une nouvelle grille, ouvrir **Paramètres → Appareils et services → EDF Zen Flex → Configurer → Importer les tarifs**, puis contrôler et confirmer les valeurs.

Une vérification infructueuse ne remplace pas les tarifs existants.



<a name="toc-section-7"></a>

## 🧩 Carte Lovelace intégrée

La **EDF Zen Flex Card** est désormais incluse dans le dépôt principal. Aucune installation séparée du plugin n'est nécessaire avec une version de l'intégration contenant cette fonctionnalité.

### Aperçus de la carte Lovelace

| Mode compact (clair) | Mode complet (sombre) |
| :---: | :---: |
| <img src="https://raw.githubusercontent.com/AuroreVgn/edf-zen-flex_card/main/assets/light.png" alt="EDF Zen Flex Card — mode compact clair" width="340"> | <img src="https://raw.githubusercontent.com/AuroreVgn/edf-zen-flex_card/main/assets/dark.png" alt="EDF Zen Flex Card — mode complet sombre" width="340"> |

### Installation et migration

1. Installer ou mettre à jour **EDF Zen Flex** et redémarrer Home Assistant.
2. Ajouter une carte manuelle :

   ```yaml
   type: custom:zen-flex-card
   title: EDF Zen Flex
   mode: full
   show_tariffs: true
   show_remaining: true
   ```

3. La ressource `/edf_zen_flex/zen-flex-card.js` est enregistrée automatiquement lorsque Lovelace le permet. Si elle est absente, l'ajouter comme **Module JavaScript** dans les ressources du tableau de bord.

### Migration depuis l'ancienne carte indépendante

1. Vérifier que `/edf_zen_flex/zen-flex-card.js` est accessible après la mise à jour de l'intégration.
2. Supprimer l'ancienne ressource `/hacsfiles/edf-zen-flex_card/zen-flex-card.js` ou `/local/zen-flex-card.js`, si présente, **sans supprimer la nouvelle ressource**.
3. Désinstaller l'ancien plugin EDF Zen Flex Card depuis HACS / Marketplace.
4. Actualiser le navigateur. Les configurations existantes `type: custom:zen-flex-card` sont conservées.

Ne pas charger les deux scripts en parallèle : ils déclarent le même type de carte.

La carte conserve les modes **complet** et **compact**, le calendrier mensuel, l'affichage des tarifs et l'éditeur graphique. Les captures sont présentées ci-dessus ; le [dépôt historique](https://github.com/AuroreVgn/edf-zen-flex_card) conserve les anciennes versions.

### Exemple de tableau de bord natif (facultatif)

Le dépôt fournit également un exemple de tableau de bord YAML reposant exclusivement sur les cartes natives de Home Assistant. Il est indépendant de la carte Lovelace intégrée et peut être utilisé sans installer de plugin supplémentaire.

- [Consulter les instructions d'installation](examples/README.md)
- [Tableau de bord YAML](examples/edf-zen-flex-dashboard.yaml)
- [Déclaration du tableau de bord](examples/edf-zen-flex-lovelace.yaml)

L'exemple utilise notamment le capteur **Jours Sobriété depuis le 1er janvier**. Toutes les entités nécessaires sont créées par l'intégration : aucun helper ni compteur manuel supplémentaire n'est requis.

<a name="toc-section-8"></a>

## ℹ️ Fonctionnement et limites

- L'historique est constitué progressivement à partir des réponses EDF : l'intégration ne reconstitue pas automatiquement toutes les journées passées.
- Le service EDF peut être indisponible ou modifier le format de ses réponses.
- La disponibilité des informations concernant demain dépend des données effectivement publiées.
- Les périodes HP/HC sont définies localement et doivent correspondre à votre contrat.
- Les données et compteurs sont calculés sur l'année civile, en heure de Paris.
- La surveillance des grilles publiques n'est pas une confirmation de leur application à un contrat individuel.
- Seul le type de jour remonte, pas les attendus (ie. consommer plus ou moins) pour le jour Bonus.

<a name="toc-section-9"></a>

## 🤝 Signaler un problème

Ouvrir une [issue GitHub](https://github.com/AuroreVgn/edf-zen-flex/issues) en indiquant la version de Home Assistant, la version de l'intégration, le comportement attendu et les journaux utiles **sans données personnelles**.

<a name="toc-section-10"></a>

## 📄 Licence

Ce projet est distribué sous licence **MIT**. Consultez le fichier [LICENSE](LICENSE).

---

**EDF Zen Flex** est un projet indépendant, développé pour la communauté Home Assistant.
