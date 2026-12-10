commandes |Role | Exemple | Mon explication |
--- | --- | --- | --- |
ls | Lister les fichiers | ls -l | Afficher le contenu du fichier avec les details|
cd | Changer le dossier | cd ~ | Ca me ramene dans mon dossier personnel|
mkdir | Creer un dossier | mkdir essaie | cree un dossier nommer "essaie|
grep | Sert a chercher un mot | grep "cloud" test.txt | Affiche les lignes qui contiennent le mot "cloud"|
chmod | Modifier les droits | chmod 600 test.txt | Seul moi peux lire et ecrire ce fichier|
ip a | rechercher son adresse ip | exple:172.28.65.120 |Ca identifie la machine |
ip route |C'est la passerelle qui permet de rejoindre d'autres reseau | exple:172.28.64 | ton ordi veut communiquer avec le serveur sur internet. Il ne peut pas directement atteindre ce reseau exterieur.Il envoie donc les donnees a sa passerelle, qui transmet vers leur destination |
cat /etc/resolv.conf | recherche du serveur DNS | exple: nameserver 172.26.64.1 | le nom indique le serveur DNS utilise; et l'adresse IP du serveur DNS|
ping -c $ google.com | le DNS traduit le nom en adresse IP |  |  |
