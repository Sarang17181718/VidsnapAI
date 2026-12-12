# from flask import Flask, render_template, request
# import uuid
# from werkzeug.utils import secure_filename
# import os

# UPLOAD_FOLDER = 'user_uploads'
# ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

# app = Flask(__name__)
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# # Create main upload folder if not exists
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# @app.route("/")
# def home():
#     return render_template("index.html")

# @app.route("/create", methods=["GET", "POST"])
# def create():
#     myid = str(uuid.uuid1())

#     if request.method == "POST":
#         print(request.files.keys())

#         rec_id = request.form.get("uuid")
#         desc = request.form.get("text")

#         for key, value in request.files.items():
#             print(key, value)

#             file = request.files[key]

#             if file:
#                 filename = secure_filename(file.filename)

#                 folder_path = os.path.join(app.config['UPLOAD_FOLDER'], rec_id)

#                 # Create UUID folder
#                 os.makedirs(folder_path, exist_ok=True)

#                 file.save(os.path.join(folder_path, filename))

#         # Save description
#         with open(os.path.join(app.config['UPLOAD_FOLDER'], rec_id, "desc.txt"), "w") as f:
#             f.write(desc)

#     return render_template("create.html", myid=myid)



# @app.route("/gallery")
# def gallery():
#     return render_template("gallery.html")

# app.run(debug=True)

def multiply(a, b):
    return a * b
