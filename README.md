# Harmony Music School Website

A Flask-based website for a music school, featuring information about classes, teachers, and a contact form.

## Setup Instructions

1. Ensure you have Python and Flask installed:
```
pip install flask
```

2. Add images to the static/images directory (recommended but optional):
   The application will create text placeholders for missing images, but for the best experience, add real images with these filenames:
   - piano.jpg
   - guitar.jpg
   - violin.jpg
   - drums.jpg
   - voice.jpg
   - hero-bg.jpg
   - cta-bg.jpg
   - school-building.jpg
   - map.jpg
   - teacher-1.jpg
   - teacher-2.jpg
   - teacher-3.jpg
   - teacher-4.jpg
   - recital-1.jpg
   - recital-2.jpg
   - recital-3.jpg
   - view-more.jpg

3. Run the application:
```
cd music_school_website
python app.py
```

4. Open your browser and navigate to:
```
http://127.0.0.1:5000
```

## Features

- Responsive design that works on mobile, tablet, and desktop
- Information about various instrument classes
- Teacher profiles
- Video gallery for performances
- Contact form with database storage
- Modern, music-themed styling

## Development

- The website is built with Flask, a Python web framework
- Frontend uses HTML5, CSS3 (with Grid and Flexbox), and JavaScript
- SQLite database for storing contact form submissions

## File Structure

- `app.py` - Main Flask application
- `templates/` - HTML templates
  - `base.html` - Base template with navigation and footer
  - `home.html` - Homepage
  - `about.html` - About page
  - `instruments.html` - Classes page
  - `videos.html` - Video gallery
  - `contact.html` - Contact form
- `static/` - Static assets
  - `css/style.css` - Main stylesheet
  - `js/script.js` - JavaScript functionality
  - `images/` - Image assets

## Customization

Feel free to customize the content, styling, and functionality to fit your specific needs. The website is designed to be easily extendable.

