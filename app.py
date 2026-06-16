from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tracks.db'
db = SQLAlchemy(app)

class Track(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    artist = db.Column(db.String(100), nullable=False)
    bpm = db.Column(db.Integer, nullable=False)
    category = db.Column(db.String(20), nullable=False)

@app.route('/')
def home():
    openers = Track.query.filter_by(category='opener').all()
    peak = Track.query.filter_by(category='peak').all()
    outro = Track.query.filter_by(category='outro').all()
    return render_template('index.html', openers=openers, peak=peak, outro=outro)

@app.route('/add', methods=['POST'])
def add_track():
    new_track = Track(
        title=request.form['title'],
        artist=request.form['artist'],
        bpm=request.form['bpm'],
        category=request.form['category']
    )
    db.session.add(new_track)
    db.session.commit()
    return redirect(url_for('home'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)