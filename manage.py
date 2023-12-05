from flask import Flask
from start import blog_init

app = blog_init()

if __name__ == '__main__':
    app.run()
