
from transformers import pipeline
import gradio as gr
llm=pipeline("text-generation",model='gpt2')

def Nani_chatgpt(text):
    response=llm(text,max_length=100)[0]['generated_text']
    return response

demo=gr.Interface(fn=Nani_chatgpt,inputs='text',outputs='text')
demo.launch()