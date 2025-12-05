from flask import Flask, render_template, request
from art import text2art

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    ascii_art = ""
    user_text = ""
    font_style = "standard" # Default font
    if request.method == 'POST':
        user_text = request.form['text_input']
        font_style = request.form['font_select']
        ascii_art = text2art(user_text, font=font_style)
        return render_template('index.html', ascii_art=ascii_art, user_text=user_text, font_style=font_style)
    return render_template('index.html', ascii_art=ascii_art, user_text=user_text, font_style=font_style)

if __name__ == '__main__':
    app.run(debug=True)
