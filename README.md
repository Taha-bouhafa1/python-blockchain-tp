# TP Blockchain — README

Ce projet consiste à implémenter une blockchain simplifiée en Python, accompagnée d'une API REST (via Flask) permettant d'interagir avec la blockchain : ajouter des transactions, miner des blocs et visualiser la chaîne.

## 1. Structure du projet

```
├── blockchain.py   # Contient la classe Blockchain et la logique de minage
├── main.py         # API Flask exposant les endpoints REST
```

## 2. Fonctionnement Général

La blockchain est une suite de blocs liés entre eux par des hash. Chaque bloc contient :

* Un index
* Un horodatage
* Une liste de transactions
* Le hash du bloc précédent
* Un nonce (utilisé pour la preuve de travail)

### Rôle du minage

Le minage sert à valider les transactions en cours et créer un nouveau bloc. Le mineur doit trouver un `nonce` qui produit un hash respectant une certaine difficulté (exemple : commençant par `0000`). Cela garantit que la blockchain est difficile à modifier.

Quand un bloc est miné :

* Toutes les transactions en attente sont ajoutées au bloc
* Le mineur reçoit une récompense automatique (transaction de type `receiver = Miner1`, `amount = 1`)

## 3. API REST

L’API permet d’interagir avec la blockchain.

| Méthode | Route               | Description                                                    |
| ------- | ------------------- | -------------------------------------------------------------- |
| GET     | `/chain`            | Affiche toute la blockchain                                    |
| POST    | `/transactions/new` | Ajoute une nouvelle transaction en attente                     |
| GET     | `/mine`             | Mine un nouveau bloc et ajoute les transactions dans la chaîne |

### Exemple : Ajouter une transaction

```
POST /transactions/new
Body (JSON) :
{
  "sender": "Alice",
  "receiver": "Bob",
  "amount": 250
}
```

### Exemple : Miner un bloc

```
GET /mine
```

Retourne un JSON contenant :

* le hash du nouveau bloc
* le numéro du bloc
* les transactions ajoutées

## 4. Exemple de résultat après minage

```
{
  "message": "New block mined!",
  "index": 2,
  "transactions": [
      { "sender": "network", "receiver": "Miner1", "amount": 1 },
      { "sender": "Zakaria", "receiver": "Taha", "amount": 250 }
  ],
  "nonce": 52909,
  "previous_hash": "00006789f1623570..."
}
```

## 5. Comment lancer le projet

```
python main.py
```

Puis dans un navigateur ou Postman :

* `http://127.0.0.1:5000/chain`
* `http://127.0.0.1:5000/transactions/new`
* `http://127.0.0.1:5000/mine`

## 6. Conclusion

Ce TP met en pratique les concepts fondamentaux d'une blockchain :

* Chaînage des blocs
* Transactions
* Preuve de travail
* Minage et validation

Il illustre comment les blockchains réelles (ex : Bitcoin) garantissent la sécurité et l'intégrité des données.
