import requests
import os
import platform
import subprocess

# Bild-URL
url = "https://static.ts.360.com/blog/wp-content/uploads/2016/08/160822-Post-fsociety-1.png"
filename = "fsociety.png"

# Bild herunterladen
print("Lade Bild herunter...")
response = requests.get(url)
with open(filename, "wb") as f:
    f.write(response.content)

print(f"Bild gespeichert als {filename}")

# Bild mit Standard-Viewer öffnen
if platform.system() == "Windows":
    os.startfile(filename)
elif platform.system() == "Darwin":  # macOS
    subprocess.call(["open", filename])
else:  # Linux
    subprocess.call(["xdg-open", filename])
