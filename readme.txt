#list files on esp
python.exe -m mpremote connect COM6 fs ls

#kopieren von esp zu pc
python.exe -m mpremote connect COM6 fs cp :boot.py .

# hard kopieren zum esp
python.exe -m mpremote connect COM6 fs cp main.py :

# damit es automatisch stertet, muss es main heissen.
python.exe -m mpremote connect COM6 fs cp roverblink.py :main.py

#löschen datei auf esp. prog stoppt dann.
python.exe -m mpremote connect COM6 fs rm main.py

# starten auf dem esp
python.exe -m mpremote connect COM6 run main.py


