# Garage dei Sorrisi ep.2 CON VOCI (voce clonata di Enea, intonata per personaggio come ep.1). Uso: python3 cartoon_ep02_voce.py [secondi anteprima...]
import pathlib, importlib.util
T = pathlib.Path(__file__).parent
s_ = importlib.util.spec_from_file_location('c3', T / 'cartoon3d.py'); C3 = importlib.util.module_from_spec(s_); s_.loader.exec_module(C3)
CG = C3.CG
CG.VD = pathlib.Path('/home/claude/smilefix-media/w51v/voice')
CG.LINES = [
    ('auto', 'e2_p1.wav', "Guardate che splendore! Mai preso un colpo in vita mia 💅"),
    ('furgone', 'e2_p2.wav', "Mai? E allora perché la tua portiera è più gialla del resto?"),
    ('auto', 'e2_p3.wav', "Ehm… è il mio lato migliore! 😅"),
    ('moto', 'e2_p4.wav', "Lato migliore… e stucco migliore! 😂"),
]
CG.TIP_WAV = 'e2_tip.wav'
CG.EP_TITLE = 'Episodio 2 · Mai preso un colpo?'
CG.TIP = "Guarda il riflesso lungo la fiancata e le fughe tra i pannelli: una carrozzeria rifatta lascia sempre dei segni."
import shutil; shutil.copy(CG.VD / 'e2_end.wav', CG.VD / 'end.wav')
C3.OUT = pathlib.Path('/home/claude/smilefix-media/w51v/garage_ep02_3d.mp4')
C3.main()
