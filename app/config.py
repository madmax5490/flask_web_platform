import os


class Config(object):
    APPNAME = 'app'
    ROOT = os.path.abspath(APPNAME)
    UPLOAD_PATH = '/static/upload'
    SERVER_PATH = ROOT + UPLOAD_PATH

    DEBUG = False
    TESTING = False
    USER = os.environ.get('POSTGRES_USER', 'madmax')
    PASSWORD = os.environ.get('POSTGRES_PASSWORD', 'madmax')
    HOST = os.environ.get('POSTGRES_HOST', '127.0.0.1')
    PORT = os.environ.get('POSTGRES_PORT', '5432')
    DB = os.environ.get('POSTGRES_DB', 'mydb')

    SQLALCHEMY_DATABASE_URI = f'postgresql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DB}'
    SECRET_KEY = 'sjfr356hj45k6h4hvb563456hjbnm'
    SQLALCHEMY_TRACK_MODIFICATIONS = True
