# extensions.py
# The Flask extensions we use, created in one place.
# app.py connects them to the app. Every other file imports them from here,
# e.g.  from extensions import db
#
# (They live in their own file so we don't get "circular import" errors
#  when auth.py, pages.py, etc. all need the same db object.)

from flask_sqlalchemy import SQLAlchemy   
from flask_bcrypt import Bcrypt           
from flask_login import LoginManager     
from flask_socketio import SocketIO       

db = SQLAlchemy()
bcrypt = Bcrypt()
login_manager = LoginManager()
# How often the server asks a browser "are you still there?", and how long an
# answer may take. The library's defaults are 25s and 20s, so a connection that
# dies without closing the tab (no "abandon") can look present for about 45s
# before this game's grace period even starts. A silent drop is noticed once a
# ping goes out and nothing comes back, which is ping_interval + ping_timeout
# in the worst case: about 10s with these values. Shorter than 5s treats an
# ordinary Wi-Fi stall as a disconnect.
socketio = SocketIO(ping_interval=5, ping_timeout=5)
