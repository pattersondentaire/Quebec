# Patterson Dentaire Québec — site statique

Ouvrez `index.html` dans un navigateur pour consulter le site. Les pages HTML et `style.css` doivent rester dans le même dossier.

## Publication sur GitHub Pages

1. Créez un dépôt GitHub.
2. Téléversez le contenu de ce dossier à la racine du dépôt.
3. Ouvrez **Settings → Pages**.
4. Sous **Build and deployment**, choisissez **Deploy from a branch**.
5. Sélectionnez la branche `main` et le dossier `/ (root)`, puis enregistrez.
6. Consultez l’adresse affichée par GitHub une fois la publication terminée.

## Remplacer le PDF de test

Remplacez `assets/manuel-test.pdf` par votre document en conservant ce nom.

## Images et contenu

Les images sont chargées depuis Unsplash et nécessitent une connexion Internet. Vérifiez leur pertinence et les conditions d’utilisation avant publication. Les catégories et promotions sont illustratives. Validez les informations commerciales et les droits d’utilisation de la marque avant de publier.

## Consulter ou remplacer le classeur Excel

La page `excel.html` affiche les données de `assets/excel.xlsx` sous forme de tableaux. Le fichier original reste téléchargeable. L’affichage est une copie des valeurs enregistrées, sans modification ni recalcul dans le navigateur.

Pour remplacer le classeur, remplacez `assets/excel.xlsx`, puis, depuis la racine du site, exécutez `python3 tools/generer_excel.py`. Publiez aussi le fichier `excel.html` régénéré. Le générateur utilise la première ligne de chaque feuille comme en-tête. Il ne reproduit pas la mise en forme Excel, les graphiques ou les calculs. Les dates stockées comme nombres peuvent apparaître sous forme de numéros de série.

Attention : sur un site public, le classeur et toutes les données affichées sont accessibles aux visiteurs. Vérifiez le contenu avant publication.

## Trier les tableaux

Dans « Classeur Excel », cliquez sur un titre de colonne pour trier par ordre croissant. Cliquez à nouveau pour inverser l’ordre. Le bouton « Ordre initial » rétablit l’ordre du fichier. Chaque feuille conserve son propre tri pendant la visite.

Le tri fonctionne dans le navigateur avec JavaScript et ne nécessite aucun serveur sur GitHub Pages. Il ne modifie pas le fichier Excel téléchargeable. Sans JavaScript, les tableaux restent consultables dans leur ordre initial.

## Filtrer les tableaux

Saisissez du texte sous un titre de colonne pour afficher les lignes correspondantes. Les filtres de plusieurs colonnes se combinent. La recherche ignore les majuscules et les accents. Le nombre de lignes visibles est indiqué au-dessus du tableau. « Effacer les filtres » affiche de nouveau toutes les lignes de la feuille, en conservant le tri courant.

Les filtres fonctionnent dans le navigateur avec JavaScript sur GitHub Pages. Ils ne modifient pas le fichier Excel.
