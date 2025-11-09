from flask import Flask, jsonify, request
from blockchain import NodeBlockchain

app = Flask(__name__)
blockchain = NodeBlockchain()

# -------------------
# Page d'accueil
# -------------------
@app.route('/', methods=['GET'])
def home():
    return "Bienvenue sur ma blockchain !"

# -------------------
# Afficher la blockchain (JSON)
# -------------------
@app.route('/chain', methods=['GET'])
def get_chain():
    chain_data = [block.__dict__ for block in blockchain.chain]
    return jsonify({'length': len(chain_data), 'chain': chain_data})

# -------------------
# Ajouter une transaction
# -------------------
@app.route('/transactions/new', methods=['POST'])
def new_transaction():
    tx_data = request.get_json()
    required_fields = ['sender', 'receiver', 'amount']
    if not all(field in tx_data for field in required_fields):
        return jsonify({'message': 'Transaction invalide !'}), 400
    blockchain.add_transaction(tx_data['sender'], tx_data['receiver'], tx_data['amount'])
    return jsonify({'message': 'Transaction added!'})

# -------------------
# Miner un bloc et renvoyer tous les détails
# -------------------
@app.route('/mine', methods=['GET'])
def mine_block():
    miner_address = request.args.get('miner')
    if not miner_address:
        return jsonify({'message': 'Merci de fournir un paramètre miner, ex: ?miner=TonNom'}), 400
    blockchain.mine_pending_transactions(miner_address)
    last_block = blockchain.get_last_block()
    return jsonify({
        'message': 'New block mined!',
        'index': last_block.index,
        'transactions': last_block.transactions,
        'hash': last_block.hash,
        'previous_hash': last_block.previous_hash,
        'nonce': last_block.nonce
    })

# -------------------
# Afficher la blockchain dans le navigateur (HTML simple)
# -------------------
@app.route('/show', methods=['GET'])
def show_chain():
    html = "<h2>Ma Blockchain</h2>"
    for block in blockchain.chain:
        html += f"<p><b>Index:</b> {block.index} | <b>Hash:</b> {block.hash} | <b>Previous:</b> {block.previous_hash} | <b>Nonce:</b> {block.nonce} | <b>Transactions:</b> {block.transactions}</p>"
    return html

# -------------------
# Lancer le serveur Flask
# -------------------
if __name__ == '__main__':
    app.run(port=5000)
