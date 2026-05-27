import os
from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient

MONGO_URI = os.getenv('MONGO_URI', 'mongodb+srv://davino:davino@cluster0.tdkcdhp.mongodb.net/?appName=Cluster0')
client = MongoClient(MONGO_URI)

db = client.dbdavino
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route("/homework", methods=["POST"])
def homework_post():
    name_receive = request.form['name_give']
    comment_receive = request.form['comment_give']
    doc = {
        'name': name_receive,
        'comment': comment_receive
    }
    db.fanmessages.insert_one(doc)
    return jsonify({'msg': 'POST request!'})

@app.route("/homework", methods=["GET"])
def homework_get():
    message_list = list(db.fanmessages.find({}, {'_id': False}))
    # Perbaikan di bawah ini: tanda kutip dihapus agar mengirim isi variabel data
    return jsonify({'messages': message_list})

if __name__ == '__main__':
    app.run('0.0.0.0', port=5000, debug=True)