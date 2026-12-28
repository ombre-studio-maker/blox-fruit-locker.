# Préparation de publication — Blox Fruits Locker jusqu'à V5.9.4

> **BLOQUÉ — NE PAS DÉPLOYER.** Cette branche part actuellement de `v6-xxl-staging` et hérite donc du code V6. L'audit du fichier `index.html` y trouve de nombreuses références V6 et seulement une mention V5.6 parmi les versions V5.x récentes. Cette branche sert à préparer et documenter le travail ; elle n'est pas encore un build public V5.9.4.

## Objectif
Préparer une publication publique qui inclut les versions V5.6 à V5.9.4 incluses. V6 reste exclue de la publication publique et suit son calendrier séparé : staff à 15 h, tous les joueurs à 17 h (heure de Paris), après validation technique.

## Règles impératives
- Cette branche est une branche de préparation uniquement.
- Ne pas modifier `main`, ne pas fusionner de branche et ne pas déclencher de déploiement public sans validation explicite distincte.
- Ne pas utiliser la base Supabase de production pour des essais, migrations ou données de test.
- Ne pas exposer les fonctionnalités V6 aux joueurs avant leur fenêtre d'accès autorisée.
- Ne pas annoncer une version comme prête tant que ses tests ne sont pas réellement passés.

## Versions dans le périmètre public
- [ ] V5.6
- [ ] V5.7
- [ ] V5.8
- [ ] V5.9
- [ ] V5.9.1
- [ ] V5.9.2
- [ ] V5.9.3
- [ ] V5.9.4

## Contrôles avant publication
- [ ] Confirmer dans le code les fonctionnalités réellement présentes pour chaque version.
- [ ] Vérifier que le numéro et le journal de versions affichés au public s'arrêtent à V5.9.4.
- [ ] Vérifier le compte à rebours et son fuseau horaire.
- [ ] Tester les fonctions de base : connexion, compte, collection, wishlist et échanges.
- [ ] Tester les boutons Discussions, Trades et Joueurs.
- [ ] Vérifier que les fonctions Owner/Admin/Testeur/YouTubeur sont correctement protégées.
- [ ] Vérifier que les éléments V6 restent masqués/inaccessibles au public avant 17 h.
- [ ] Exécuter les contrôles JavaScript et les tests fonctionnels sur un environnement isolé.
- [ ] Vérifier que l'environnement de test ne pointe pas vers Supabase production.
- [ ] Obtenir la validation explicite du responsable du projet.

## Blocages connus à résoudre
- La branche de staging a été identifiée comme utilisant le projet Supabase de production : aucun déploiement de cette branche ne doit être lancé avant isolation de l'environnement.
- La checklist V6 existante est encore décochée et demande une URL de prévisualisation dédiée ainsi que des données fictives.
- Le workflow staging ne réalise actuellement qu'un contrôle syntaxique JavaScript ; il ne remplace pas les tests fonctionnels.
- Les fonctionnalités de notifications e-mail et push ne doivent pas être considérées comme disponibles sans implémentation et tests.

## État
Préparation créée le 28 décembre 2026. Aucun déploiement public, aucune fusion vers `main`, aucune modification de données Supabase de production effectués par cette préparation.
