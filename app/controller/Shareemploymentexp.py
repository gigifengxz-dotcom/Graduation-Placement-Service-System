from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/share_employment', methods=['GET', 'POST'])
def share_employment():
    if request.method == 'POST':
         # Get the input text and image
        text_experience = request.form['text_experience']
        image_experience = request.files['image_experience']

        # Do something with the text and image, such as saving to a database and a file system

        # Redirect to a success page
        return render_template('UserPage.html')

        # Render the share_employment page
    return render_template('Shareemploymentexp.html')