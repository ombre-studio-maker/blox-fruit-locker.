# Préparation de publication — Blox Fruits Locker jusqu'à V5.9.4

## État réel vérifié le 28 décembre 2026 à 14 h 15 (heure de Paris)

**Statut : BLOQUÉ — préparation uniquement, aucune publication autorisée.**

Cette branche a été créée depuis `main`, et non depuis `v6-xxl-staging`, pour repartir de la base publique.

### Base publique constatée
- Le fichier `index.html` de `main` affiche encore `Blox Fruits Locker v5.4` dans le titre et les métadonnées de partage.
- Le journal de versions embarqué dans ce fichier contient V5.4, V5.3, V5.2, V5.1 et V5.0, puis des versions antérieures.
- Les entrées V5.5, V5.6, V5.7, V5.8, V5.9, V5.9.1, V5.9.2, V5.9.3 et V5.9.4 ne sont pas présentes dans ce journal.
- La recherche de commits du dépôt n'a pas fourni de commits identifiables pour V5.5 à V5.9.4.
- Le code actuel comporte les boutons Discussions, Trades et Joueurs, mais leur présence dans le HTML ne prouve pas leur fonctionnement en navigateur.

### Conséquence
Il serait incorrect de simplement changer le titre en V5.9.4 ou d'ajouter des lignes de journal : cela ferait croire que des versions et fonctionnalités ont été livrées alors qu'elles ne sont pas confirmées dans le code public.

## Versions demandées
- [ ] V5.5 — à retrouver ou reconstruire à partir des changements validés.
- [ ] V5.6 — fonctionnalités et tests à confirmer.
- [ ] V5.7 — fonctionnalités et tests à confirmer.
- [ ] V5.8 — fonctionnalités et tests à confirmer.
- [ ] V5.9 — fonctionnalités et tests à confirmer.
- [ ] V5.9.1 — fonctionnalités et tests à confirmer.
- [ ] V5.9.2 — fonctionnalités et tests à confirmer.
- [ ] V5.9.3 — fonctionnalités et tests à confirmer.
- [ ] V5.9.4 — fonctionnalités et tests à confirmer.

## Contrôles indispensables
- [ ] Récupérer les changements et le contenu exacts prévus pour chaque version.
- [ ] Appliquer les changements sur cette branche de préparation, un lot à la fois.
- [ ] Contrôler la syntaxe JavaScript et les erreurs de chargement.
- [ ] Tester connexion, comptes, sauvegardes, collections, wishlist et échanges.
- [ ] Tester Discussions, Trades et Joueurs avec un compte connecté et déconnecté.
- [ ] Vérifier les droits Owner, Admin, Testeur et YouTubeur côté serveur.
- [ ] Vérifier le journal, le numéro de version et le compte à rebours.
- [ ] Vérifier l'absence de régression et les affichages mobile/ordinateur.
- [ ] Utiliser un environnement de test Supabase isolé pour tout test qui écrit des données.
- [ ] Obtenir une validation explicite avant fusion ou publication.

## Calendrier annoncé
- 15 h : V6 pour le staff, uniquement si les tests et l'isolation sont confirmés.
- 17 h : V6 pour tous les joueurs, uniquement après validation explicite.
- La préparation V5.9.4 ne doit pas exposer de fonctionnalités V6 au public.

## Sécurité de cette préparation
- Branche : `release-v5.9.4-clean`, créée depuis `main`.
- Aucun changement sur `main`.
- Aucun merge et aucun déploiement.
- Aucune modification de données Supabase de production.
- Ne pas utiliser `v6-xxl-staging` comme base de publication V5 : cette branche contient du travail V6 et pointe vers la configuration Supabase de production.
