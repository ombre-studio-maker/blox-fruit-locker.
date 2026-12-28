# Blox Fruits Locker V6 XXL — checklist de recette staff

> Document de préparation uniquement. Cette checklist ne signifie pas qu'une prévisualisation V6 est actuellement accessible. Ne commencez les essais qu'après communication d'une URL de test vérifiée par le responsable du projet.

## 1. Conditions avant les essais

- [ ] Le responsable fournit une URL de prévisualisation dédiée et confirme qu'elle pointe vers la branche `v6-xxl-staging`.
- [ ] Vérifier que l'URL n'est pas le site public GitHub Pages.
- [ ] Confirmer que les essais n'utilisent aucune base de production ni données réelles de joueurs.
- [ ] Utiliser des comptes de test autorisés et des données fictives.
- [ ] Noter le navigateur, l'appareil, la date et la version/commit testés.

**Arrêt immédiat** si l'URL, l'environnement ou l'isolation des données n'est pas confirmé.

## 2. Contrôle commun (tous les rôles)

- [ ] Connexion et déconnexion avec un compte de test.
- [ ] Affichage correct du profil et du rôle.
- [ ] Menu supérieur repliable et dépliable.
- [ ] Compte à rebours visible même lorsque le haut de page est replié.
- [ ] Affichage correct sur ordinateur, tablette et téléphone.
- [ ] Aucun bouton visible ne reste sans réaction.
- [ ] Aucune erreur bloquante dans la console du navigateur.

## 3. Matrice d'accès attendue

Tester chaque ligne avec un compte de test distinct. Ne pas modifier les rôles de vrais membres.

| Compte de test | Accès attendu |
|---|---|
| Owner | Accès aux panneaux Owner, Admin, Testeur et YouTubeur |
| Admin | Accès au panneau Admin ; aucun accès aux fonctions réservées Owner |
| Testeur (`testeur`) | Accès au panneau Testeur uniquement parmi les panneaux staff |
| YouTubeur (`youtubeur`) | Accès au panneau YouTubeur et à ses missions |
| Joueur standard | Aucun panneau staff ni donnée staff |

- [ ] Les boutons sont masqués pour les rôles non autorisés.
- [ ] Une URL directe ou un appel non autorisé est également refusé côté serveur/RLS.
- [ ] Les refus d'accès ne divulguent pas de données privées.
- [ ] Le rôle Testeur est cohérent partout (`testeur` / `premium_tester`) ; signaler toute divergence, ne pas la contourner.

## 4. Panneau Owner

- [ ] Consulter la liste des membres du staff et vérifier les rôles affichés.
- [ ] Vérifier les réglages du compte à rebours.
- [ ] Vérifier l'historique des versions et les champs modifiables.
- [ ] Vérifier les évaluations de compte (valeur/rareté) et les droits de modification.
- [ ] Vérifier annonces, événements, statistiques et journal d'audit si présents.
- [ ] Toute action sensible demande une confirmation claire.
- [ ] Ne pas supprimer, réinitialiser ou modifier de vrais comptes.

## 4 bis. Notifications de publication
- [ ] Publier une version de test avec un compte Owner et vérifier la création d'une annonce dans le centre de notifications.
- [ ] Vérifier la réception d'un e-mail sur l'adresse de test vérifiée et la prise en compte des préférences.
- [ ] Vérifier la réception d'une notification push sur chaque appareil de test ayant accordé son autorisation.
- [ ] Vérifier qu'aucune notification push n'est envoyée à un appareil qui n'a pas donné son autorisation ou qui s'est désabonné.
- [ ] Vérifier les audiences : joueur standard, Owner, Admin, Testeur et YouTubeur ne reçoivent que les annonces auxquelles leur rôle leur donne accès.
- [ ] Vérifier qu'une même publication ne déclenche pas plusieurs envois identiques.
- [ ] Simuler un échec d'envoi et vérifier le suivi, la journalisation et la reprise contrôlée.
- [ ] Vérifier que les préférences e-mail et push sont indépendantes.
- [ ] Vérifier que les adresses e-mail et abonnements push ne sont jamais visibles par d'autres joueurs.
- [ ] Vérifier les options de désinscription et les règles de consentement.

## 5. Panneau Admin

- [ ] Consulter les signalements et rapports fictifs.
- [ ] Tester le traitement d'un rapport de bug fictif.
- [ ] Vérifier les suggestions et annonces autorisées.
- [ ] Confirmer qu'un Admin ne peut pas attribuer le rôle Owner ni utiliser les réglages Owner.

## 6. Panneau Testeur

- [ ] Consulter les fonctions en accès anticipé autorisées.
- [ ] Ouvrir une mission de test et suivre sa checklist.
- [ ] Envoyer un rapport de bug fictif avec étapes de reproduction.
- [ ] Joindre une capture d'écran si la fonction est disponible.
- [ ] Vérifier l'historique des tests et l'état de validation.
- [ ] Vérifier que les essais restent isolés des données des joueurs.

## 7. Panneau YouTubeur

- [ ] Consulter les missions et leurs consignes.
- [ ] Vérifier les nouveautés à présenter et les échéances.
- [ ] Soumettre un lien vidéo de test et un commentaire fictif.
- [ ] Vérifier la revue staff : validation ou demande de correction.
- [ ] Vérifier l'historique des missions et récompenses.
- [ ] Vérifier les informations de chaîne sur le profil.

## 8. Fonctions essentielles et catalogue

- [ ] Compte à rebours : date définie et état sans mise à jour programmée.
- [ ] Historique : nom, numéro et description de version cohérents.
- [ ] Hellfire Gas : présence dans la catégorie attendue, image et fiche visibles ; ne pas créer de doublon.
- [ ] Collection personnelle, wishlist et comparateur d'échanges si inclus dans le build.
- [ ] Vérifier que les changements de test ne persistent pas dans les données réelles.

## 9. Rapport de bug à transmettre

Pour chaque anomalie, fournir :
- Rôle du compte de test (jamais le mot de passe ni l'adresse e-mail).
- Appareil, système et navigateur.
- URL de prévisualisation et SHA du commit testé.
- Étapes exactes pour reproduire.
- Résultat attendu et résultat observé.
- Capture d'écran/vidéo si possible.
- Gravité : bloquant / majeur / mineur.

## 10. Validation finale

- [ ] Aucun défaut bloquant ouvert.
- [ ] Accès vérifiés côté interface **et** côté serveur.
- [ ] Essais sur ordinateur et mobile terminés.
- [ ] Responsable du projet valide explicitement le résultat.
- [ ] Aucun déploiement public sans validation explicite distincte.

**État initial :** checklist préparée dans la branche staging. Les cases restent décochées tant qu'un membre du staff n'a pas réellement effectué et documenté le test.
