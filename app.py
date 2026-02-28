from flask import Flask, render_template
import socket
import os

app = Flask(__name__)

@app.route('/')
def index():
  # Получаем имя контейнера или сервера
  hostname = socket.gethostname()
  # Получаем версию из переменной окружения (полезно для DevOps)
  version = os.getenv('APP_VERSION', '1.0.0')
  
  return render_template('index.html', hostname=hostname, version=version)

if __name__ == '__main__':
  # Слушаем на всех интерфейсах (важно для Docker)
  app.run(host='0.0.0.0', port=5000)
