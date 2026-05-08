from flask import Flask, redirect, url_for, session, jsonify
from authlib.integrations.flask_client import OAuth

app = Flask(__name__)
app.secret_key = "SECRET_KEY"

oauth = OAuth(app)

# Configure Github OAuth
github = oauth.register(
name='github',  client_id='Ov23li5ugfw7F6TmH6vu',
client_secret='c9c6f9bce1136bf5230e1a7b639578ee66fb0a3d', access_token_url='https://github.com/login/oauth/access_token',

authorize_url='https://github.com/login/oauth/authorize', api_base_url='https://api.github.com/', client_kwargs={'scope': 'user:email'},
)

# Login route
@app.route('/login')
def login():
    return  github.authorize_redirect('http://localhost:5000/callback')

# Callback route
@app.route('/callback')
def callback():

    token = github.authorize_access_token()
    user = github.get('user', token=token)  

    session['user'] = user.json()
    return redirect('/profile')

# Protected API
@app.route('/profile')

def profile():
    if 'user' not in session:
        return redirect(url_for('login'))
    return jsonify(session['user'])

#bonus Protected API
@app.route('/api/secure_data')
def secure_data():
    if 'user' not in session:
        return jsonify({"error": "Unauthorized"}), 401
    
    return jsonify({"message": "This is protected data accessible only to authenticated users.",
                     "user": session['user']['login'] })
   

# Logout route
@app.route('/logout')
def logout():
    session.pop('user', None)
    return"Logged out successfully", 200

# Run Application
if __name__ == '__main__':
    app.run(debug=True)
   