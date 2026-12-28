# Blox Fruits Locker — V6 XXL

## Objectif
Préparer une refonte majeure sans publier les nouveautés sur le site public avant validation et autorisation explicite de l'Owner.

## Règles de livraison
- Développement sur la branche `v6-xxl-staging`, jamais directement sur `main`.
- Ne pas déclencher GitHub Pages depuis la branche de préparation.
- Ne pas modifier la base Supabase de production pour des essais non isolés.
- Chaque bouton, panneau, formulaire et action doit être testé.
- Ne pas supprimer de fonctionnalité existante sans autorisation.
- La publication publique est prévue le lundi 28 décembre 2026 à 17 h (heure de Paris), sous réserve de validation explicite de l'Owner.

## Audit initial du dépôt et de Supabase (28 décembre 2026)

### Éléments confirmés
- Le dépôt public est `ombre-studio-maker/blox-fruit-locker.`.
- Le site est encore étiqueté v5.4 dans le titre HTML et les métadonnées Open Graph/Twitter.
- Le compte à rebours permanent et le bouton horloge existent dans le code. Le bouton de réglage est réservé aux rôles Owner/Admin.
- Les zones de code Owner et Admin existent dans le panneau cloud, mais leur affichage et leurs permissions doivent être retestés.
- L'espace YouTubeur existe actuellement comme onglet de la fenêtre Communauté, pas comme panel autonome.
- Les tables Supabase de missions YouTubeur existent : `bfl_creator_missions` et `bfl_creator_mission_submissions`. Elles sont actuellement vides.
- Les tables de préparation d'accès anticipé existent : `bfl_early_access_releases` et `bfl_early_access_features`.
- Les tables publiques inspectées ont RLS activé.

### Défauts ou écarts détectés
- Une entrée de skin `Gas > Hellfire` existe déjà dans les données de skins du HTML, avec une image BFFR. Son affichage réel dans le catalogue et le chargement de l'image restent à vérifier ; ne pas recréer une entrée en double.
- Une zone Accès anticipé/Testeur existe dans la fenêtre cloud du compte, mais ce n'est pas encore un panel autonome. Le code avertit que la préversion et l'isolation des sauvegardes ne sont pas déployées.
- Un tableau de missions YouTubeur existe dans l'onglet communautaire, mais il n'est pas encore un panel autonome. L'accès Owner/Admin à la gestion des missions est présent dans le code de préparation.
- Aucun système d'évaluation de compte par étoiles/notes sur 10 n'a été retrouvé.
- Les politiques RLS des tables d'accès anticipé vérifient le rôle `premium_tester`, alors que la table `user_roles` accepte le rôle `testeur`. Cette incohérence doit être corrigée et testée avant de compter sur l'accès anticipé.
- L'audit Supabase signale des avertissements sur des fonctions SECURITY DEFINER accessibles à des rôles authentifiés/anon, ainsi que la protection contre les mots de passe compromis désactivée. Chaque fonction doit être examinée individuellement avant toute modification.
- La date cible confirmée pour la sortie V6 est le lundi 28 décembre 2026 à 17 h, heure de Paris. La mécanique de bascule et ses délais réels doivent être testés avant de promettre une disponibilité à la seconde près.

## Liste des travaux V6 XXL

### A. Corrections et demandes antérieures
- [ ] Vérifier/rétablir l'affichage de la skin Gas > Hellfire, déjà présente dans les données, sans créer de doublon.
- [ ] Retester et rétablir l'accès au panel Owner.
- [ ] Retester et rétablir l'accès au panel Admin.
- [ ] Réparer tous les boutons qui s'affichent sans action.
- [ ] Réparer les fenêtres, paramètres et formulaires défectueux.
- [x] Rendre la zone supérieure pliable/dépliable (branche de préparation ; contrôle de syntaxe réussi, test visuel navigateur restant).
- [ ] Garder le compte à rebours visible en permanence.
- [ ] Afficher exactement « Mise à jour dans 0 jour 0 heure 0 minute » si aucune date valide n'est programmée.
- [ ] Garder un bouton horloge indépendant pour les paramètres du compte à rebours.
- [ ] Garder un bouton de paramètres indépendant pour l'historique des versions.
- [ ] Permettre à l'Owner de créer, modifier, numéroter et décrire les versions.
- [ ] Synchroniser le numéro de version dans le titre, les métadonnées et l'interface.
- [ ] Ajouter l'évaluation de la valeur du compte sur 10.
- [ ] Ajouter l'évaluation de la rareté du compte sur 10.
- [ ] Inclure les Testeurs et YouTubeurs dans l'annuaire du staff.
- [ ] Garantir un affichage ordinateur/tablette/téléphone.

### B. Panels du staff
- [ ] Panel Owner autonome : accès à tous les panels et permissions.
- [ ] Panel Admin autonome : modération et outils d'administration autorisés.
- [ ] Panel Testeur autonome : versions de test, missions, checklist, rapports et historique.
- [ ] Panel YouTubeur autonome : missions de présentation, liens vidéo, validation et récompenses.
- [ ] Corriger l'accès anticipé pour le rôle `testeur` dans les politiques RLS.
- [ ] Vérifier les permissions côté serveur, pas seulement masquer les boutons.
- [ ] Vérifier qu'un Owner peut utiliser les quatre panels.

### C. Nouvelles fonctionnalités joueurs
- [ ] Profils personnalisés.
- [ ] Collection personnelle et wishlist améliorées.
- [ ] Comparateur d'échanges.
- [ ] Créateur/enregistrement de builds.
- [ ] Wiki et guide interactif.
- [ ] Calendrier des événements.
- [ ] Succès, trophées et récompenses.
- [ ] Classements communautaires.
- [ ] Centre de notifications.
- [ ] BFL Assistant et BFL Live (à concevoir et valider).

### H. Notifications automatiques de mise à jour
- [ ] À chaque publication officielle d'une version, créer automatiquement une annonce de mise à jour avec numéro de version, date et notes de publication.
- [ ] Créer une notification dans le centre de notifications du site pour les comptes concernés.
- [ ] Envoyer un e-mail à l'adresse vérifiée associée au compte, selon les préférences de communication de l'utilisateur et les règles applicables.
- [ ] Envoyer une notification Web Push sur chaque appareil ayant explicitement autorisé les notifications et enregistré son abonnement.
- [ ] Respecter les audiences et droits d'accès : les joueurs reçoivent les annonces publiques ; les membres du staff reçoivent également les annonces qui concernent leurs rôles et leurs versions de test autorisées.
- [ ] Permettre à chaque utilisateur de gérer séparément ses préférences e-mail et notifications push ; ne jamais activer les notifications push sans consentement sur l'appareil.
- [ ] Éviter les envois en double avec un identifiant unique de publication et un suivi d'état par destinataire/canal.
- [ ] Prévoir les tentatives de reprise en cas d'échec, la journalisation des envois et un suivi des erreurs depuis le panneau Owner.
- [ ] Sécuriser le service d'e-mail et les envois push côté serveur ; aucune clé secrète ni clé service_role dans le navigateur.
- [ ] Ne jamais exposer les adresses e-mail, abonnements push ou données privées des autres utilisateurs dans les interfaces publiques.
- [ ] Tester avec des comptes et appareils fictifs : joueur standard, Owner, Admin, Testeur et YouTubeur ; vérifier les audiences, les préférences, les doublons, les échecs et les désabonnements.
- [ ] Vérifier les règles de consentement et de désinscription des e-mails avant l'activation en production.

### D. Refonte visuelle et expérience
- [ ] Identité visuelle BFL cohérente.
- [ ] Menu principal réorganisé.
- [ ] Navigation et animations soignées.
- [ ] Interface adaptative.
- [ ] États de chargement, erreurs et confirmations cohérents.
- [ ] Accessibilité clavier et lisibilité.

### E. Sécurité et qualité
- [ ] Vérifier toutes les politiques RLS et les fonctions SECURITY DEFINER.
- [ ] Vérifier que les permissions Owner/Admin/Testeur/YouTubeur sont imposées côté serveur.
- [ ] Vérifier les validations d'URL, formulaires et données.
- [ ] Vérifier qu'aucune clé Supabase secrète/service_role n'est exposée dans le navigateur.
- [ ] Contrôler les erreurs JavaScript et les flux de connexion.
- [ ] Tester les fonctions principales sur plusieurs tailles d'écran.

### F. Publication
- [ ] Définir une nouvelle date/heure de sortie.
- [ ] Faire tester la V6 par le staff sur un environnement de test isolé.
- [ ] Corriger les anomalies bloquantes.
- [ ] Obtenir la validation explicite de l'Owner.
- [ ] Publier la V6 sur `main` uniquement après validation.
- [ ] Vérifier GitHub Pages, l'URL publique, le titre et les métadonnées après publication.

### G. Maintenance, sauvegarde et déconnexion lors du lancement V6
- [ ] Avant la maintenance, afficher à tous les visiteurs un avis clair expliquant la grande mise à jour, la fermeture temporaire et la reconnexion obligatoire.
- [ ] Laisser le temps nécessaire aux formulaires et modifications en cours de s'enregistrer, puis bloquer les nouvelles écritures pendant la maintenance.
- [ ] Sauvegarder et vérifier les données utilisateur et les dernières modifications validées avant toute déconnexion.
- [ ] Fermer temporairement l'accès au site pendant la bascule.
- [ ] Déconnecter les sessions de tous les utilisateurs sans supprimer, désactiver, recréer ou réinitialiser aucun compte.
- [ ] Ne modifier ni les mots de passe, ni les rôles, ni les inventaires, ni les profils, ni les autres données enregistrées.
- [ ] Réouvrir le site en V6 et permettre à chacun de se reconnecter avec son compte existant.
- [ ] Utiliser uniquement une fonction serveur sécurisée pour invalider les sessions ; ne jamais exposer une clé Supabase service_role dans le navigateur.
- [ ] Tester le parcours complet avec des comptes de test et vérifier que les comptes et leurs données sont toujours présents après reconnexion.
- [ ] Prévoir un retour arrière sûr si le déploiement échoue ; ne pas laisser le site bloqué en maintenance.
- [ ] Ne jamais lancer la déconnexion générale avant que les sauvegardes et contrôles préalables soient terminés.

**Règle absolue : la procédure de lancement déconnecte les utilisateurs, elle ne supprime jamais leurs comptes.**


## Avancement de la préparation staff (28 décembre 2026)

- La branche `v6-xxl-staging` contient les modifications de préparation ; la branche `main` est restée inchangée lors des derniers contrôles.
- Le workflow GitHub Actions de staging a réussi avec les étapes de pliage de l'en-tête, de préparation des fonctions staff/YouTubeur et de vérification syntaxique JavaScript.
- Le panneau Testeur lit encore les tables Supabase de production ; son propre texte d'avertissement confirme que l'isolation des collections n'est pas encore en place. Ne pas donner le feu vert aux tests qui écrivent dans les données réelles.
- Les politiques RLS d'accès anticipé vérifient encore le rôle `premium_tester`, alors que les comptes utilisent `testeur`. À corriger et vérifier dans un environnement de test isolé avant ouverture aux testeurs.
- Un aperçu staff ne doit pas être publié sur GitHub Pages depuis cette branche : le site Pages public suit `main`. Il faut un hébergement de préversion distinct avec contrôle d'accès staff.
- La création d'une branche de base de données Supabase isolée a été évaluée à **0,01344 USD par heure** (tarif récurrent horaire). Elle nécessite l'accord de l'utilisateur avant création.
- Aucune mise en ligne de préversion staff ni modification de la base de production n'a été effectuée dans cette étape.

## Statuts
- Préparation : en cours.
- Développement : non terminé.
- Tests fonctionnels : à effectuer.
- Publication publique : non autorisée à ce stade.
