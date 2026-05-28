from flask import Flask 
import redis
import os
import psycopg2

app=Flask(__name__)

redis_client = redis.Redis(host='redis',port=6379)
db_conn=psycopg2.connect(host="db",database="testdb",user="postgres",password="postgres")

@app.route('/')
def home():
    redis_client.incr('hits')
    cursor=db_conn.cursor()
    cursor.execute("SELECT version();")
    db_version=cursor.fetchone()
    return f"Hello! Hits (Redis): {redis_client.get('hits').decode('utf-8')}, DB Version: {db_version[0]}"

app.run(host='0.0.0.0',port=5000)