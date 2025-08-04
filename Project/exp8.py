from wordcloud import WordCloud
import matplotlib.pyplot as plt

my_name='Anusha'
hashtags=['Human','Developer','Analytic','Coder','Good Person','Human','Human','Developer','Analytic','Coder','Good Person','Human','Human','Developer','Analytic','Coder','Good Person','Human','Human','Developer','Analytic','Coder','Good Person','Human']
text=(my_name+' ')*1000000+' '.join(hashtags*50)

text=""" ChatGPT | OpenAI
With ChatGPT, you can type or start a real-time voice conversation by tapping the soundwave icon in the mobile app. Click the web search icon to get fast, timely answers with links to relevant …

Other content from openai.com
ChatGPT Capabilities Overview - OpenAI Help Center
Introducing ChatGPT - OpenAI
ChatGPT - OpenAI Help Center
See more
 
OpenAI Help Center
https://help.openai.com › en › articles
ChatGPT Capabilities Overview - OpenAI Help Center
ChatGPT reads and synthesizes content across multiple online sources and produces cited, structured outputs. Useful for strategy, reports, and literature reviews. Learn more about deep …

TechRadar
https://www.techradar.com › news › chatgpt-explained
ChatGPT explained – everything you need to know about the AI …
ChatGPT is an AI chatbot that was initially built on a family of Large Language Models (or LLMs), collectively known as GPT-3. OpenAI is currently using its GPT-4 models in the free version of...

News about ChatGPT
bing.com › news
ChatGPT Launches Study Mode


 · 31m · on MSN
ChatGPT launches study mode for students: Available in India for free; how to use this latest feature
ChatGPT introduces 'Study Mode' in India. This new feature helps students with studies and exam …



 · 3h · on MSN
OpenAI Study Mode For ChatGPT Is Here: How To Use, Features, And More, All You Need To Know


 · 22h
How students can learn using ChatGPT's new Study Mode that's available for all users: A step-by-step guide

See all
AI, Sam Altman and GPT


 · 6h
ChatGPT 5 Is Coming Out In August And OpenAI CEO Sam Altman Is Scared: Know Why
The Financial Express
The Financial Express
 · 1d
OpenAI CEO Sam Altman says GPT-5 powered ChatGPT makes him feel useless: Here’s why

Fiiber on MSN
Fiiber on MSN
 · 1d
Sam Altmans says GPT 5 AI is so smart, it made him feel useless ahead of imminent launch

See all
Related News

India Today on MSN
India Today on MSN
 · 1h
Think twice before asking ChatGPT for salary advice, it may tell women to ask for less pay


 · 1h
OpenAI's GPT-5 may arrive on Microsoft Copilot alongside ChatGPT: Report

See all
Explore More News
India
OpenAI
Meta
Artificial intelligence
Sam Altman
See more news
Videos of ChatGPT
bing.com › videos
11:33:24
ChatGPT Full Course For 2025 | ChatGPT Tutorial For Beginners | ChatGPT Course | Simplilearn
1.5K views1 day ago """
print(text)
wc=WordCloud(width=800,height=400,background_color='white').generate(text)
plt.figure(figsize=(10,5))
plt.imshow(wc,interpolation='bilinear')
plt.axis('off')
plt.show()