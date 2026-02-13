from flask import Flask, render_template, request, Blueprint
from transformers import pipeline
from model.model import model

main = Blueprint('main', __name__)

sentiment_analyzer = pipeline('sentiment-analysis', model='blanchefort/rubert-base-cased-sentiment-med')

@main.route('/',methods=['GET','POST'])
def index():
    if request.method == 'POST':
        user_text = request.form['user_input']
        message = model(user_text)
        response = f"Ты написал{message.user_input}"
        return render_template('response.html',response=response)
    else:
        return render_template('index.html')


