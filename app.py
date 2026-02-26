from flask import Flask, render_template, request, jsonify
import sympy as sp
import numpy as np

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

# ==========================
# NEWTON RAPHSON
# ==========================
@app.route("/newton", methods=["POST"])
def newton():
    try:
        data = request.json
        x = sp.symbols('x')

        f_expr = sp.sympify(data["function"])
        f_prime = sp.diff(f_expr, x)

        guess = float(data["guess"])
        tol = float(data["tolerance"])
        max_iter = int(data["iterations"])

        steps = []

        for i in range(max_iter):
            f_val = float(f_expr.subs(x, guess))
            f_prime_val = float(f_prime.subs(x, guess))

            if f_prime_val == 0:
                return jsonify({"error": "Derivative became zero."})

            new_guess = guess - (f_val / f_prime_val)
            steps.append(f"Iteration {i+1}: {new_guess}")

            if abs(new_guess - guess) < tol:
                return jsonify({"result": new_guess, "steps": steps})

            guess = new_guess

        return jsonify({"result": guess, "steps": steps})

    except Exception as e:
        return jsonify({"error": str(e)})

# ==========================
# SIMPSON 1/3 RULE
# ==========================
@app.route("/simpson", methods=["POST"])
def simpson():
    try:
        data = request.json
        x = sp.symbols('x')

        f_expr = sp.sympify(data["function"])
        a = float(data["a"])
        b = float(data["b"])
        n = int(data["n"])

        if n % 2 != 0:
            return jsonify({"error": "Intervals must be even."})

        h = (b - a) / n
        total = float(f_expr.subs(x, a)) + float(f_expr.subs(x, b))

        for i in range(1, n):
            xi = a + i*h
            coef = 4 if i % 2 != 0 else 2
            total += coef * float(f_expr.subs(x, xi))

        result = (h/3) * total
        return jsonify({"result": result})

    except Exception as e:
        return jsonify({"error": str(e)})

# ==========================
# TAYLOR METHOD
# ==========================
@app.route("/taylor", methods=["POST"])
def taylor():
    try:
        data = request.json
        x, y = sp.symbols('x y')

        f_expr = sp.sympify(data["function"])
        x_val = float(data["x"])
        y_val = float(data["y"])
        h = float(data["h"])
        steps_num = int(data["steps"])

        steps = []

        for i in range(steps_num):
            f_val = float(f_expr.subs({x: x_val, y: y_val}))
            y_val = y_val + h*f_val
            x_val = x_val + h
            steps.append(f"Step {i+1}: x={x_val}, y={y_val}")

        return jsonify({"result": y_val, "steps": steps})

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)