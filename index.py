from flask import Flask, send_file
import matplotlib.pyplot as plt
import io

app = Flask(__name__)
data_store = {}

def set_data(x, y, z=None):
    data_store['x'] = x
    data_store['y'] = y
    data_store['z'] = z

@app.route('/')
def show_plot():
    x = data_store['x']
    y = data_store['y']
    z = data_store['z']
    fig = plt.figure()
    if z is None:
        plt.plot(x, y)
    else:
        ax = fig.add_subplot(111, projection='3d')
        ax.plot(x, y, z)
    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    buf.seek(0)
    return send_file(buf, mimetype='image/png')

if __name__ == '__main__':
    app.run(port=5000)
