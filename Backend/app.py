from flask import Flask
from flask_cors import CORS
from Backend.database import Base, engine
from Backend.routes.request_routes import request_bp

app = Flask(__name__)
CORS(app)  # allow frontend access

# import routes
app.register_blueprint(request_bp)

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    app.run(debug=True)