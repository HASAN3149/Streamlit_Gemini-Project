
from google import genai
from dotenv import load_dotenv
import os
import io
from gtts import gTTS

##loading the environment variable
load_dotenv()
my_api_key = os.getenv("GEMINI_API_KEY")

#initializing a client
client = genai.Client(api_key = my_api_key)

##ekhane 3 ta functionality er jonne function banabo pore just main file e function call korbo
##so that the code looks more organized

##Note generate

def note_generator(images):
    #content generate korar jonne client  call korbo

    prompt = '''Summerize  the picture in note format in Bangla at maximum 100 word
      make sure to add necessary markdown to differentiate different section'''
    response = client.models.generate_content(
        model= 'gemini-3-flash-preview',
        #Jehetu eta ekta multi modal (image and text both) we will pass a list in content
        contents= [images ,prompt ]
    )

    return response.text # response ta text hishabe return korbe 


def audio_transcription(text):
    speech = gTTS(text,lang = 'bn',slow = False)

    audio_buffer = io.BytesIO() #eta ram e ekta space create korbe audio er jonne tai locally save hbe na  cloud e deploy korle resource kom khabe 

    speech.write_to_fp(audio_buffer)
    return audio_buffer


def quizz_generator(image,difficulty):
    prompt = f'Generate 3 quizzes in Bangla based on the{difficulty}. Make sure to add markdown to differentiate the options. Add correct answer too,after the quizz '

    
    response = client.models.generate_content(
        model= 'gemini-3-flash-preview',
        #Jehetu eta ekta multi modal (image and text both) we will pass a list in content
        contents= [image ,prompt ]
    )

    return response.text