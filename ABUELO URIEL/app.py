from flask import Flask, render_template, request, redirect, url_for
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# 🔹 Carpeta para guardar archivos
UPLOAD_FOLDER = os.path.join(app.static_folder, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# 🔹 Base de datos en memoria
publicaciones = []
ADMIN_KEY = "uriel123"  # Clave secreta para publicar y borrar


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/juegos")
def juegos():
    return render_template("juegos.html")


@app.route("/publicaciones", methods=["GET", "POST"])
def publicaciones_view():
    global publicaciones
    if request.method == "POST":
        clave = request.form.get("clave")
        texto = request.form.get("texto")
        archivo = request.files.get("archivo")

        if clave == ADMIN_KEY:
            nueva_pub = {
                "texto": texto,
                "archivo": None,
                "tipo": None,
                "likes": 0,
                "dislikes": 0,
                "id": len(publicaciones),
            }

            if archivo and archivo.filename != "":
                safe_name = secure_filename(archivo.filename)
                file_path = os.path.join(app.config["UPLOAD_FOLDER"], safe_name)
                archivo.save(file_path)

                file_url = url_for('static', filename=f'uploads/{safe_name}')
                ext = safe_name.rsplit('.', 1)[-1].lower()

                if ext in ["mp4", "mov", "avi", "webm"]:
                    tipo = "video"
                elif ext in ["png", "jpg", "jpeg", "gif", "webp"]:
                    tipo = "imagen"
                elif ext in ["pdf", "txt", "doc", "docx"]:
                    tipo = "documento"
                else:
                    tipo = "archivo"

                nueva_pub["archivo"] = file_url
                nueva_pub["tipo"] = tipo

            publicaciones.append(nueva_pub)

    return render_template("publicaciones.html", publicaciones=publicaciones)


@app.route("/like/<int:pub_id>")
def like(pub_id):
    publicaciones[pub_id]["likes"] += 1
    return redirect(url_for("publicaciones_view"))


@app.route("/dislike/<int:pub_id>")
def dislike(pub_id):
    publicaciones[pub_id]["dislikes"] += 1
    return redirect(url_for("publicaciones_view"))


@app.route("/delete/<int:pub_id>", methods=["POST"])
def delete(pub_id):
    clave = request.form.get("clave")
    if clave == ADMIN_KEY:
        publicaciones.pop(pub_id)
    return redirect(url_for("publicaciones_view"))


@app.route("/juego/<nombre>")
def juego(nombre):
    if nombre in ["bomberman", "snake", "pacman"]:
        return render_template(f"{nombre}.html")
    return redirect(url_for("juegos"))


@app.route("/juegos/snake")
def snake():
    return render_template("snake.html")


if __name__ == "__main__":
    # 🔹 Render usa la variable de entorno PORT
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=False, host="0.0.0.0", port=port)