article=input("entrez le nom de l'article : ")
prix=float(input("entrez le prix de l'article : "))
quantite=int(input("entrez la quantité de l'article : "))
total=prix*quantite
remise=total * 10 / 100
print(f"Article : {article}")
print(f"Prix : {prix}")
print(f"Quantité : {quantite}")
print(f"Total : {total}")
print(f"Remise : {remise}")