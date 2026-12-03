from googletrans import Translator
from gtts import gTTS

translator = Translator()
text = "where"

translated = translator.translate(text, src="hi", dest="te")
print(translated.text)

speech = gTTS(text=translated.text, lang="te")
speech.save("clg.mp3")
