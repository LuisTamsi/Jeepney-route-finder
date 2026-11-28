from flask import Flask
from get import app as get_bp
from post import app as post_bp
from put import app as put_bp
from delete import app as delete_bp

app = Flask(__name__)

app.register_blueprint(get_bp)
app.register_blueprint(post_bp)
app.register_blueprint(put_bp)
app.register_blueprint(delete_bp)
if __name__ == '__main__':
    app.run()
