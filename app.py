
import streamlit as st
from api_calling import note_generator,audio_transcription,quizz_generator
from PIL import Image #amra image gula directly gemini ke dite parbona tai ei function import korbo

st.title("NOTE SUMMARY AND QUIZ GENERATOR" ,anchor= False  )

st.markdown('Upload upto 3 images to generate Note summary and Quizzes')

st.divider()

#Sidebar er portion
with st.sidebar:
    st.header('Controls')
    #image upload er portion
    images = st.file_uploader(
        'upload the photos of your note',
        type = ['jpg','png','jpeg'] ,
                accept_multiple_files= True
    )
##Multiple image neyar khetre
    pil_images = []
    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)

##image sajano and show kora 
    if images:
        st.subheader ("Your uploaded images ")
        if len(images)>3: #jodi image 3 tar beshi upload kore tbe error message show korbe 
            st.error("upload at max 3 images")
        else:
            col = st.columns(len(images))

            
            for i,img in  enumerate(images): ##image gula pashapashi load korbe 
                with col[i]:   #0 number column er jonne 0 numbr image and others in their positions
                    st.image(img) #image ta show korabe 
## Quizz portion
#Dificulty level
    selected_option = st.selectbox(
        'Enter the difficulty level of your quiz',
        ("Easy" ,'Medium','Hard'),
        index= None  ##konon option select na korle error show korbe 
    )

 ##selected option show koranor jonne 
    # if selected_option:
    #     st.markdown(f'you selected **{selected_option}** as dificulty level of your quiz')
    # else:
    #     st.error('You must select a Difficulty')
    pressed = st.button('Click the button to initiate AI', type= 'primary')


if pressed :
    #images ache kina check korbo. not images mane -images = true ,so not true means false tar mane loop cholbe na 
    # ar images na thakle false not false means true mane loop cholbe 
    if not images:
        st.error("You must upload 1 images")   

    if not selected_option:
        st.error('You must select a dificulty level')
 #For container , tinta container lagbe NOTE ,AUDIO , Quiz

    if images and selected_option: #Jodi image ar option select kora hoy
        #Note
        with st.container(border = True):
            st.subheader("Your Note")

        ##eta amra replace korbo gemini api diye
            with st.spinner('Ai is writing notes for you'): ##note section e spinner ghure bolbe note generate hocche 
                generated_notes = note_generator(pil_images)

                st.markdown(generated_notes)

        ##Audio Transcript
        with st.container(border = True):
            st.subheader("Audio Transcript")
            with st.spinner('Ai is generating audio for you'):
                ##cleaning the markdown
                generated_notes =generated_notes.replace('#','') 
                generated_notes =generated_notes.replace('*','') 
                generated_notes =generated_notes.replace('-','') 
                generated_notes =generated_notes.replace('`','') 

            ##eta amra replace korbo gemini api diye
                audio_transcript = audio_transcription(generated_notes)

                st.audio(audio_transcript)

        #Quizz
        with st.container(border = True):
            st.subheader(f" Quiz ({selected_option}) Dificulty")
            with st.spinner('Ai creating quizzes  for you'):
        ##eta amra replace korbo gemini api diye
                quizzes = quizz_generator(pil_images,selected_option) 
                st.markdown(quizzes)




   

    
