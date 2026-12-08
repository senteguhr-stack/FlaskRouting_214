
from flask import Flask, render_template, redirect, url_for, request

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/success/<name>')
def success(name):
    return 'Welcome %s' % name


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = request.form.get('nm')

        if not user:
            return 'Nama tidak boleh kosong!', 400

        return redirect(url_for('success', name=user))


if __name__ == '__main__':
    app.run(debug=True)
