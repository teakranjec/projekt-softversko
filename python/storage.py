import json

#Spremanje poruka

def save_message(file, message):
    try: #probaj procitati
        with open(file, "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append(message) #nadodaj novi message

    with open(file, "w") as f: #ubaci ga u listu poruka
        json.dump(data, f, indent=2)