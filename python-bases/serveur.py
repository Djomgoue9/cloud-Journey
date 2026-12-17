#c'est un code qui permet de verifier si une adresse ip est valide
import ipaddress
import subprocess
#subprocess permet a python d'executer une commande systeme

class Serveur:
    def __init__(self, nom, ip):
        self.nom = nom
        self.ip = ip
        self.statut = "inconnu"

    def ping(self):
        ipaddress.ip_address(self.ip)

        r = subprocess.run(
            ["ping", "-c", "1", "-W", "1", self.ip],
            capture_output=True
        )

        self.statut = "en ligne" if r.returncode == 0 else "hors ligne"

        return self.statut
