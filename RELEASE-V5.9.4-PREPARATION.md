# Préparation de publication — Blox Fruits Locker jusqu'à V5.9.4

## État réel vérifié le 28 décembre 2026 à 14 h 15 (heure de Paris)

**Statut : BLOQUÉ — préparation uniquement, aucune publication autorisée.**

Cette branche a été créée depuis `main`, et non depuis `v6-xxl-staging`, pour repartir de la base publique.

### Base publique constatée
- Le fichier `index.html` de `main` affiche encore `Blox Fruits Locker v5.4` dans le titre et les métadonnées de partage, alors que V5.5 avait été annoncée comme publiée pour le compte à rebours public et l'activation des boutons. Cette incohérence doit être résolue avant de choisir le numéro public.
- Le journal de versions embarqué dans ce fichier contient V5.4, V5.3, V5.2, V5.1 et V5.0, puis des versions antérieures.
- Les entrées V5.5, V5.6, V5.7, V5.8, V5.9, V5.9.1, V5.9.2, V5.9.3 et V5.9.4 ne sont pas présentes dans ce journal.
- La recherche de commits du dépôt n'a pas fourni de commits identifiables pour V5.5 à V5.9.4.
- Le code actuel comporte les boutons Discussions, Trades et Joueurs, mais leur présence dans le HTML ne prouve pas leur fonctionnement en navigateur.

### Conséquence
Il serait incorrect de simplement changer le titre en V5.9.4 ou d'ajouter des lignes de journal : cela ferait croire que des versions et fonctionnalités ont été livrées alors qu'elles ne sont pas confirmées dans le code public.

## Périmètre fonctionnel annoncé par version
- [ ] **V5.5 — structure et stabilisation :** compte à rebours public visible et actualisé automatiquement ; réglages du compte à rebours réservés Owner/Admin. Les autres boutons doivent être testés individuellement.
- [ ] **V5.6 — rôles et permissions :** boutons Trades, Discussions et Joueurs ; actualisation de la connexion ; correction des règles Testeur, de l'accès YouTubeur et des droits Owner. Les accès staff restent protégés.
- [ ] **V5.7 — compte à rebours et historique :** vérifier l'affichage public du compte à rebours et le journal des versions, avec gestion réservée aux rôles autorisés.
- [ ] **V5.8 — catalogue et Hellfire Gas :** vérifier la présence de Hellfire Gas, son image correcte et l'intégrité du catalogue.
- [ ] **V5.9 — quatre panels staff :** Owner, Admin, Testeur et YouTubeur ; vérifier séparation, contenu et permissions de chaque espace.
- [ ] **V5.9.1 — fonctionnalités complémentaires :** périmètre détaillé à retrouver avant implémentation.
- [ ] **V5.9.2 — corrections et stabilisation :** corriger les anomalies des versions précédentes et refaire les tests de non-régression.
- [ ] **V5.9.3 — préparation des tests :** préparer les scénarios, comptes de test et environnement isolé.
- [ ] **V5.9.4 — vérification finale :** contrôle final de chaque fonctionnalité, des rôles et des versions avant validation.

## Contrôles indispensables
- [ ] Retrouver les détails précis des fonctionnalités complémentaires V5.9.1 et tout élément non spécifié.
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
