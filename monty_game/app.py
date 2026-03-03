from flask import Flask, render_template, request, session, url_for
import random
import os

app = Flask(__name__)
app.secret_key = "supersecretkey"
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start')
def start():
    # Генерируем машину ОДИН раз
    session['car'] = random.randint(1, 3)

    # Обнуляем прошлые данные
    session['user_choice'] = None
    session['opened'] = None

    return render_template("choose.html")

@app.route('/choose', methods=['POST'])
def choose():
    user_choice = int(request.form['door'])
    session['user_choice'] = user_choice

    car = session['car']

    doors = [1, 2, 3]
    possible_to_open = [d for d in doors if d != user_choice and d != car]

    opened = random.choice(possible_to_open)
    session['opened'] = opened

    return render_template("decision.html",
                           user_choice=user_choice,
                           opened=opened)

@app.route('/final', methods=['POST'])
def final():
    switch = request.form['switch']

    car = session['car']
    user_choice = session['user_choice']
    opened = session['opened']

    if switch == "yes":
        final_choice = [d for d in [1,2,3] if d != user_choice and d != opened][0]
    else:
        final_choice = user_choice

    if final_choice == car:
        result = "ПОБЕДА! Вы выиграли машину!"
    else:
        result = "К сожалению, это коза"

    return render_template("result.html",
                           result=result,
                           car=car)

if __name__ == '__main__':
    app.run(debug=True)