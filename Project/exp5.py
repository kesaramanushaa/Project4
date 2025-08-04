import gradio as gr

def reverse(text):
    return text[::-1]

demo=gr.Interface(fn=reverse,inputs=gr.Textbox(lines=5,placeholder="Enter text to reverse"),outputs='text',title='Text Reverse',description="Enter some text to reverse")
demo.launch()
