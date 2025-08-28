import os
from app import create_app
from flask import send_from_directory, abort

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

# Create Flask application
app = create_app(os.getenv('FLASK_ENV', 'development'))

# ✅ Generic uploads route for multiple folders (company_logos, resumes, etc.)
@app.route('/uploads/<folder>/<filename>')
def uploaded_file(folder, filename):
    allowed_folders = {'company_logos', 'resumes', 'profile_images'}  # Add more if needed
    if folder not in allowed_folders:
        abort(404)  # Security: only serve known folders

    abs_dir = os.path.join(os.getcwd(), 'uploads', folder)
    abs_path = os.path.join(abs_dir, filename)
    print(f"➡️ Trying to serve file: {abs_path}")

    if not os.path.exists(abs_path):
        print("🚫 File not found!")
        abort(404)

    return send_from_directory(abs_dir, filename)

if __name__ == '__main__':
    # Run the application
    app.run(
        host=os.getenv('FLASK_HOST', '127.0.0.1'),
        port=int(os.getenv('FLASK_PORT', 5000)),
        debug=os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    )
