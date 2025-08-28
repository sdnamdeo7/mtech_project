from flask import Flask, render_template, request
from static_code import static_code_analysis
from llm_code import get_reposnse

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result_static = ""
    result_llm = ""
    user_code = ""

    if request.method == "POST":
        user_code = request.form["code"]
        result_static = static_code_analysis(user_code)
        result_llm = get_reposnse(user_code)

    return render_template("index.html",
                           code=user_code,
                           result_static=result_static,
                           result_llm=result_llm)

if __name__ == "__main__":
    #app.run(host="127.0.0.1", port=8080, debug=True)
    app.run(host="0.0.0.0", port=8080, debug=True)
    # app.run(host="127.0.0.1", port=5000, debug=True)
    
