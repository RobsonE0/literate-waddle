from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/hello')
def hello():
	return "Hello World!"

@app.route('/cache-me')
def cache():
	return "nginx will cache this response"

@app.route('/info')
def info():
	# resp = {
	# 	'connecting_ip': request.headers['X-Real-IP'],
	# 	'proxy_ip': request.headers['X-Forwarded-For'],
	# 	'host': request.headers['Host'],
	# 	'user-agent': request.headers['User-Agent']
	# }
	resp = request.headers
	# return jsonify(resp)
	return print(resp)

@app.route('/flask-health-check')
def flask_health_check():
	return "success"

@app.route('/test')
def test():
	req = requests.get("https://api.namefake.com")
	namedict = req.json()
	return namedict["name"]

@app.route('/')
def joke():
	req1 = requests.get("https://api.chucknorris.io/jokes/random")
	jokedict = req1.json()
	return jokedict["value"]