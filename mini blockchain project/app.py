from flask import Flask, render_template, request, redirect
from blockchain import Blockchain, generate_keys, sign_transaction, verify_transaction

app = Flask(__name__)
blockchain = Blockchain()
private_key, public_key = generate_keys()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        sender = request.form["sender"]
        receiver = request.form["receiver"]
        amount = request.form["amount"]
        transaction = f"{sender} → {receiver}: ${amount}"

        # Sign and verify transaction
        signature = sign_transaction(private_key, transaction)
        if verify_transaction(public_key, transaction, signature):
            blockchain.add_block(transaction)


        return redirect("/")  

    return render_template("index.html", chain=blockchain.chain)


if __name__ == "__main__":
    app.run(debug=True)
