from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
@app.route("/index")
def index():
	return render_template("paneladm.html")

@app.route("/usuarios")
def usuarios():
    return render_template("usuarios.html")

@app.route("/productos")
def productos():
    return render_template("productos.html")

@app.route("/mensajes")
def mensajes():
    return render_template("mensajes.html")

if __name__ == '__main__':
	app.run(debug=True, port=5001)
