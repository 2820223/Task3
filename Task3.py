from flask import Flask, request
from math import gcd

app = Flask(__name__)

@app.route('/missbahodirova_gmail_com')
def lcm_endpoint():
    x = request.args.get('x')
    y = request.args.get('y')

    if not (x and y and x.isdigit() and y.isdigit()):
        return "NaN"

    x, y = int(x), int(y)

    if x == 0 or y == 0:
        return "0"

    return str(x * y // gcd(x, y))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
