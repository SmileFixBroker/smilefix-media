# Garage dei Sorrisi ep.3 – Il regalo perfetto? (richiami per telaio). Voci Cartesia ep1.
import pathlib, importlib.util, shutil
T = pathlib.Path(__file__).parent
s_ = importlib.util.spec_from_file_location('c3', T / 'cartoon3d.py'); C3 = importlib.util.module_from_spec(s_); s_.loader.exec_module(C3)
CG = C3.CG
CG.VD = pathlib.Path('/home/claude/smilefix-media/w52v/voice')
CG.LINES = [
    ('auto', 'e3_p1.wav', "Guardate qua: lucida, col pieno e un fiocco rosso. Sono il regalo perfetto! 🎁"),
    ('furgone', 'e3_p2.wav', "Regalo perfetto? E il richiamo della casa, l'hai mai fatto?"),
    ('auto', 'e3_p3.wav', "Richiamo? Io a Natale ricevo solo auguri! 🎄"),
    ('moto', 'e3_p4.wav', "Fiocco rosso fuori… e richiamo aperto dentro! 😂"),
]
CG.TIP_WAV = 'e3_tip.wav'
CG.EP_TITLE = 'Episodio 3 · Il regalo perfetto?'
CG.TIP = "Prima di comprare un usato, inserisci il numero di telaio sul sito richiami della casa: scopri se c'è un intervento ancora da fare. È gratis."
import sys
C3.OUT = pathlib.Path('/home/claude/smilefix-media/w52v/garage_ep03_3d.mp4')
C3.main()
