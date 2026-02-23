
from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import login_required, usd

# Configure application
app = Flask(__name__)

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///estoque.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response

# NO LOGIN REQUIRED ROUTES

@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""  
    session.clear()

    if request.method == "POST":
        added_username = request.form.get("username")
        added_password = request.form.get("password")

        if not added_username:
            flash("must provide username", "danger")
        elif not added_password:
            flash("must provide password", "danger")
        
        rows = db.execute("SELECT * FROM users WHERE username = ?", added_username)

        if len(rows) != 1 or not check_password_hash(rows[0]["hash"], added_password):
            flash("invalid username and/or password", "danger")
            return render_template("login.html")
        
        session["user_id"] = rows[0]["id"]
        return redirect("/")
    
    return render_template("login.html")

@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    session.clear()
    if request.method == "POST":
        added_username = request.form.get("username")
        added_password = request.form.get("password")
        added_confirmation = request.form.get("confirmation")

        if not added_username:
            flash("must provide username", "danger")
        elif not added_password:
            flash("must provide password", "danger")
        elif not added_confirmation:
            flash("must provide password confirmation", "danger")
        elif added_password != added_confirmation:
            flash("passwords do not match", "danger")
        else:     
            hashed_password = generate_password_hash(added_password)
            try:
                db.execute("INSERT INTO users (username, hash) VALUES(?, ?)", added_username, hashed_password)
                flash("registered successfully", "success")
            except:
                flash("username already exists", "danger")
                return render_template("register.html")
            
        
    return render_template("register.html")

# LOGIN REQUIRED ROUTES
@app.route("/")
@login_required
def dashboard():
    total_products = db.execute("SELECT COUNT(*) AS total FROM produtos")[0]["total"]
    total_outputs_today = db.execute("SELECT COUNT(*) AS total FROM saidas WHERE DATE(created_at) = DATE('now')")[0]["total"]
    valor_estoque = db.execute("SELECT SUM(price * estoque) AS total_value FROM produtos")[0]["total_value"] or 0
    custo_estoque = db.execute("SELECT SUM(custo * estoque) AS total_cost FROM produtos")[0]["total_cost"] or 0
    ultimos = db.execute("SELECT * FROM saidas JOIN produtos ON saidas.produtos_id = produtos.id ORDER BY saidas.created_at DESC LIMIT 5")

    return render_template("dashboard.html", total_products=total_products, total_outputs_today=total_outputs_today, valor_estoque=valor_estoque, custo_estoque=custo_estoque, ultimos=ultimos, user_id=session["user_id"])

@app.route("/register_products", methods=["GET", "POST"])
@login_required
def cadastrar_produtos():
    if request.method == "POST":
        added_nome = request.form.get("product_name")
        added_descricao = request.form.get("product_description")
        added_custo = request.form.get("product_cost")
        added_price = request.form.get("product_price")
        added_estoque = request.form.get("product_quantity")
        added_barcode = request.form.get("barcode")

        if not added_nome:
            flash("must provide product name", "danger")
            return render_template("register_products.html")
        elif not added_custo:
            flash("must provide product cost", "danger")
            return render_template("register_products.html")
        elif not added_price:
            flash("must provide product price", "danger")
            return render_template("register_products.html")
        elif not added_estoque:
            flash("must provide product quantity", "danger")
            return render_template("register_products.html")

        if not added_barcode:
            import time
            added_barcode = f"BAR{int(time.time())}"  # Gera um código de barras único baseado no timestamp atual

        added_custo = float(added_custo)
        added_price = float(added_price)
        added_estoque = int(added_estoque)

        db.execute("INSERT INTO produtos (name, description, custo, price, barcode, estoque) VALUES(?, ?, ?, ?, ?, ?)", added_nome, added_descricao, added_custo, added_price, added_barcode, added_estoque)
        flash("Product registered successfully", "success")

        return redirect("/register_products")
    
    return render_template("register_products.html")

@app.route("/reports", methods=["GET", "POST"])
@login_required
def relatorios():
    saidas = db.execute("SELECT * FROM saidas JOIN produtos ON saidas.produtos_id = produtos.id ORDER BY saidas.created_at DESC")

    return render_template("reports.html", saidas=saidas, user_id=session["user_id"])

@app.route("/products", methods=["GET", "POST"])
@login_required
def products():
    produtos = db.execute("SELECT * FROM produtos")

    for produto in produtos:
        price = float(produto["price"])
        custo = float(produto["custo"])
        estoque = int(produto["estoque"])

        produto["price_formatted"] = usd(price)
        produto["custo_formatted"] = usd(custo)
        produto["total_value"] = usd(price * estoque)
        produto["total_cost"] = usd(custo * estoque)

    return render_template("products.html", produtos=produtos, user_id=session["user_id"])

      
@app.route("/register_outputs", methods=["GET", "POST"])
@login_required
def registrar_saidas():
    if request.method == "POST":
        added_product_name = request.form.get("product_name")
        added_output_quantity = request.form.get("output_quantity")
        if not added_product_name:
            flash("must provide product name", "danger")
            return render_template("register_output.html")
        elif not added_output_quantity:
            flash("must provide output quantity", "danger")
            return render_template("register_outputs.html")
        
        try:
            quantidade = int(added_output_quantity) # Converte a quantidade para inteiro
            if quantidade <= 0:
                flash("output quantity must be a positive integer", "danger")
                return render_template("register_outputs.html")
        except ValueError:
            flash("output quantity must be a positive integer", "danger")
            return render_template("register_outputs.html")
        
        produto = db.execute("SELECT * FROM produtos WHERE name = ?", added_product_name)
        if not produto:
            flash("product not found", "danger")
            return render_template("register_outputs.html")
        
        produto_id = produto[0]["id"]
        estoque_atual = produto[0]["estoque"]

        if estoque_atual < quantidade: # Verifica se há estoque suficiente
            flash("insufficient stock for this output", "danger")
            return render_template("register_outputs.html")

        db.execute("INSERT INTO saidas (produtos_id, quantidade) VALUES(?, ?)", produto_id, quantidade) # Registra a saída
        db.execute("UPDATE produtos SET estoque = estoque - ? WHERE id = ?", quantidade, produto_id) # Atualiza o estoque do produto
        flash("Output registered successfully", "success")
        return redirect("/register_outputs")

    lista_produtos = db.execute("SELECT * FROM produtos")
    return render_template("register_outputs.html", produtos=lista_produtos)


@app.route("/delete_product/<int:product_id>", methods=["POST"])
@login_required
def delete_product(product_id):
    if request.method == "POST":
        produto = db.execute("SELECT * FROM produtos WHERE id = ?", product_id) # Verifica se o produto existe
        saidas_produtos = db.execute("SELECT * FROM saidas WHERE produtos_id = ?", product_id) # Verifica se há saídas registradas para o produto
        if not produto:
            flash("product not found", "danger")
            return redirect("/products")
        elif saidas_produtos:   
            flash("cannot delete product with registered outputs", "danger")
            return redirect("/products")
        else:
            db.execute("DELETE FROM produtos WHERE id = ?", product_id)
            flash("Product deleted successfully", "success")
            return redirect("/products")
        
    return render_template("products.html")
    
if __name__ == "__main__":
    app.run(debug=True)
