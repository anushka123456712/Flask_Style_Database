from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column, Integer, String
from flask import Flask, render_template, url_for

app= Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']="sqlite:///Blogs.db"
db=SQLAlchemy(app)
class blog_post(db.Model):
    id=Column(Integer,primary_key=True)
    image=Column(String(100))
    title=Column(String(90))
    subtitle=Column(String(90))
@app.route('/')
def index():
    data=blog_post.query.all()
    print (data)
    return render_template('index.html')

if __name__=='__main__':
    with app.app_context():
        db.create_all()
        app.run(debug=True)