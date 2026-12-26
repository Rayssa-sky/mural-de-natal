from flask import Flask, render_template, request, redirect
import json
import os

ARQUIVO = "recados.json"

app = Flask(__name__)
recados=[{"nome": "Dinda", "mensagem":"Minha afilhada querida, eu desejo muitas bençãos na sua vida , Deus ilumine seu caminho e lhe dê muitos anos de vida.Dinda te ama e sempre irá cuidar e tomar conta de você, beijos de luz!"}]
if os.path.exists(ARQUIVO):
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        recados = json.load(f)

def salvar():
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(recados, f, ensure_ascii=False, indent=4)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nome = request.form["enviou"].strip()
        mensagem = request.form["env_recado"].strip()
        if nome and mensagem:
            novo = {"nome": nome, "mensagem": mensagem}
            recados.append(novo)
            salvar()
        return redirect("/")
    return render_template("index.html", recados=recados)


app.run()