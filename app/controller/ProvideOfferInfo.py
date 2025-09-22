from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Route to display the page for uploading university offer information
@app.route('/university_offer_info', methods=['GET'])
def university_offer_info():
    return render_template('ProvideOfferInfo.html')

    # Route to handle form submission for university offer information
@app.route('/submit_university_offer_info', methods=['POST'])
def submit_university_offer_info():
# Retrieve form data
    university_name = request.form['university_name']
    program_name = request.form['program_name']
    offer_date = request.form['offer_date']
    offer_image = request.files['offer_image']

    # Save offer image to server
    offer_image.save('static/offer_images/' + offer_image.filename)

    # Store university offer information in database or file
    with open('university_offers.txt', 'a') as f:
        f.write(university_name + ',' + program_name + ',' + offer_date + ',' + offer_image.filename + '\n')

        # Redirect to user page after submission
    return redirect(url_for('user_page'))