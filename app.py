from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
  # return "Hello! this is Flask!"

  # version 2.0

  return "The flask app is running successfully"

if __name__ == "__main__":
  app.run(host='0.0.0.0', port=5000)


