duree_ensecondes = int(input("Entrez la durée en secondes : "))
heures = duree_ensecondes //3600
minutes = (duree_ensecondes % 3600)//60
secondes = duree_ensecondes % 60
print(f"Heures : {heures}, Minutes : {minutes}, Secondes : {secondes}")