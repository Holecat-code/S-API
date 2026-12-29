from flask import Flask, request

pin = 'yourpin'

app = Flask(__name__)
data = "1 c RED s 49"


@app.route("/", methods=["GET", "PUT", "POST"])
def index():
    global data
    method = request.method
    if method == "GET":
        interp()       
        return f'{data}'
        
    if method == "PUT":
        usr = request.headers.get('pin')
        if usr == pin:
             interp()
             raw = request.get_data(as_text=True)
             if not raw:
                 return "NullBody"
             text = raw.encode("utf-8")
             return '', 200
        else:
            return "Wrong passworld", 404
        return "Error", 404
    if method == "POST":
        code = request.headers.get("pin")
        if code == pin:
            interp()
            sf = request.get_data(as_text=True)
            if not sf:
                return "NullBody", 404
            text += f"\n{sf.encode("utf-8")}\n"
            return f'{text}', 200
        else:
            return "Wrong passwold", 404
            
def interp():
    global data
    nr = data.lower().split()
    print("Power:" + nr[0])
    
    commands = ["c", "s"]
    
    for i in commands:
            if i in nr:
                col = nr.index(i)
                if i == "c":
                    color = nr[col+1] 
                if i == "s":
                    speed = nr[col+1]
                    
    print(f"Color:{color} \nSpeed:{speed}")

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=False)
