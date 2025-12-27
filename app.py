from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os
from datetime import datetime

# Create Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'music_school_secret_key'
app.config['DATABASE'] = os.path.join(app.root_path, 'music_school.db')
app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'images')

# Database setup
def get_db():
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql') as f:
            db.executescript(f.read().decode('utf8'))
        db.commit()

# Create database tables if they don't exist
def setup_database():
    try:
        # Always ensure the table exists, even if the file exists
        with app.app_context():
            db = get_db()
            db.execute('''
                CREATE TABLE IF NOT EXISTS contacts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL,
                    phone TEXT,
                    message TEXT NOT NULL,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            db.commit()
        print("Database setup completed successfully.")
    except Exception as e:
        print(f"Database setup error: {str(e)}")

# Initialize database
setup_database()

# Check for required image directories
def ensure_directories():
    # Create image directories if they don't exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(os.path.join(app.root_path, 'static', 'videos'), exist_ok=True)
    
    # Create placeholder images for development
    placeholder_images = [
        'piano.jpg', 'guitar.jpg', 'violin.jpg', 'drums.jpg', 'voice.jpg',
        'hero-bg.jpg', 'cta-bg.jpg', 'school-building.jpg', 'map.jpg',
        'teacher-1.jpg', 'teacher-2.jpg', 'teacher-3.jpg', 'teacher-4.jpg',
        'recital-1.jpg', 'recital-2.jpg', 'recital-3.jpg', 'view-more.jpg'
    ]
    
    for img in placeholder_images:
        img_path = os.path.join(app.config['UPLOAD_FOLDER'], img)
        if not os.path.exists(img_path):
            try:
                # Create a simple placeholder
                with open(img_path, 'w') as f:
                    f.write("Placeholder for " + img)
                print(f"Created placeholder for {img}")
            except Exception as e:
                print(f"Could not create placeholder for {img}: {str(e)}")

# Ensure required directories exist
ensure_directories()

# Context processor to add datetime to all templates
@app.context_processor
def inject_now():
    return {'now': datetime.now()}

# Routes
@app.route('/')
def home():
    # Check if required images exist and provide fallbacks
    try:
        return render_template('home.html', active_page='home')
    except Exception as e:
        app.logger.error(f"Error rendering home page: {str(e)}")
        return f"Error loading page. Please ensure all required files are in place. Error: {str(e)}", 500

@app.route('/about')
def about():
    try:
        return render_template('about.html', active_page='about')
    except Exception as e:
        app.logger.error(f"Error rendering about page: {str(e)}")
        return f"Error loading page. Please ensure all required files are in place. Error: {str(e)}", 500

@app.route('/instruments')
def instruments():
    instruments = [
        {
            'name': 'Piano',
            'description': 'Learn to play the piano with our experienced teachers. Available for all skill levels.',
            'image': 'piano.jpg',
        },
        {
            'name': 'Guitar',
            'description': 'Master acoustic or electric guitar with personalized lessons tailored to your musical interests.',
            'image': 'guitar.jpg',
        },
        {
            'name': 'Violin',
            'description': 'Develop proper technique and musicality with our violin instructors.',
            'image': 'violin.jpg',
        },
        {
            'name': 'Drums',
            'description': 'Learn rhythm and coordination with our drum lessons for beginners to advanced players.',
            'image': 'drums.jpg',
        },
        {
            'name': 'Voice',
            'description': 'Develop your singing voice with proper technique and breathing exercises.',
            'image': 'voice.jpg',
        }
    ]
    try:
        return render_template('instruments.html', active_page='instruments', instruments=instruments)
    except Exception as e:
        app.logger.error(f"Error rendering instruments page: {str(e)}")
        return f"Error loading page. Please ensure all required files are in place. Error: {str(e)}", 500

@app.route('/videos')
def videos():
    videos = [
        {
            'title': 'Student Piano Recital',
            'description': 'Watch our students perform classical pieces in our annual recital.',
            'youtube_id': 'sample1',
        },
        {
            'title': 'Guitar Workshop',
            'description': 'Highlights from our weekend guitar workshop.',
            'youtube_id': 'sample2',
        },
        {
            'title': 'Teacher Showcase',
            'description': 'Our teachers demonstrate their skills in this collaborative performance.',
            'youtube_id': 'sample3',
        }
    ]
    try:
        return render_template('videos.html', active_page='videos', videos=videos)
    except Exception as e:
        app.logger.error(f"Error rendering videos page: {str(e)}")
        return f"Error loading page. Please ensure all required files are in place. Error: {str(e)}", 500

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        message = request.form.get('message')
        
        # Validate form data
        if not name or not email or not message:
            flash('Please fill in all required fields.', 'error')
        else:
            # Save to database
            try:
                db = get_db()
                db.execute(
                    'INSERT INTO contacts (name, email, phone, message) VALUES (?, ?, ?, ?)',
                    (name, email, phone, message)
                )
                db.commit()
                flash('Thank you for your message! We will get back to you soon.', 'success')
                return redirect(url_for('contact'))
            except Exception as e:
                flash(f'An error occurred: {str(e)}', 'error')
    
    # Get location information
    location = {
        'address': 'Hanuman Enclave Muppas Panchavati Colony Road No-3, Hyderabad-Telangana-500075',
        'phone': '8472894526',
        'email': 'somaduttadivine@gmail.com',
        'hours': 'Monday - Friday: 9am - 8pm, Saturday: 10am - 6pm, Sunday: Closed'
    }
    
    try:
        return render_template('contact.html', active_page='contact', location=location)
    except Exception as e:
        app.logger.error(f"Error rendering contact page: {str(e)}")
        return f"Error loading page. Please ensure all required files are in place. Error: {str(e)}", 500

if __name__ == '__main__':
    app.run(debug=True)

