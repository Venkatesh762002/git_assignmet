from flask import Flask,jsonify,request
import os
import pymongo
from dotenv  import load_dotenv

load_dotenv()
MONGODB=os.getenv('MONGODB')
client=pymongo.MongoClient(MONGODB)
db=client.to_do
collection=db['tasks']

app=Flask(__name__)

@app.route('/submittodoitem',methods=['POST'])
def submit():
    data=dict(request.json)
    collection.insert_one(data)
    return jsonify({
        "result":"successfull"
    })

@app.route('/view')
def view():
    data=list(collection.find())
    for item in data:
        item.pop('_id')
    return jsonify({
        "data":data
    })    

if __name__ == '__main__':
    app.run(host='127.0.0.1',port=9000,debug=True)