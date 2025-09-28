Booklet Project

A web application built with Django and MongoDB Atlas for managing and showcasing books.  
Users can sign up, create listings, upload images, and explore available books.  



Features
- User authentication (Sign up / Login / Logout)
- Profile management
- Add, edit, and delete book listings
- Upload and fetch book images
- Search and filter books
- MongoDB Atlas cloud database integration



Tech Stack
   Frontend: HTML, CSS  
   Backend: Python, Django  
   Database: MongoDB Atlas  
   Version Control: Git & GitHub  



Project Structure
booklet_project/
│
├── booklet_project/        
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── books/                   
│   ├── __init__.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   ├── migrations/
│   │   └── __init__.py
│   └── templates/
│       └── books/
│           ├── home.html
│           ├── making_list.html
│           └── seller_dashboard.html
│
├── users/               
│   ├── __init__.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   ├── migrations/
│   │   └── __init__.py
│   └── templates/
│       └── users/
│           ├── login.html
│           ├── signup.html
│           ├── profile.html
│           └── editProfile.html
│
├── static/             
│   ├── css/
│   │   ├── editProfile.css
│   │   ├── home.css
│   │   ├── login.css
│   │   ├── making_list.css
│   │   ├── profile.css
│   │   ├── seller_dashboard.css
│   │   └── signup.css
│   └── images/
│       ├── listingicon.png
│       ├── logo.png
│       └── profile.svg
│
├── media/                   
│
├── manage.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore


Installation

1. Clone the repo
   ```bash
   git clone https://github.com/siddhi9142/booklet_project.git
   cd booklet_project
   ```

2.Create a virtual environment
   ```bash
   python -m venv venv
   source venv/bin/activate   # for Linux/Mac
   venv\Scripts\activate      # for Windows
   ```

3.Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4.Set up MongoDB Atlas
     Go to [MongoDB Atlas](https://www.mongodb.com/atlas/database)  
     Create a free cluster  
     Get your connection string (looks like):  
     ```
     mongodb+srv://<username>:<password>@cluster0.abcd.mongodb.net/booklet
     ```
   - In your `settings.py`, configure:
     ```python
     DATABASES = {
         'default': {
             'ENGINE': 'djongo',
             'NAME': 'booklet',
             'CLIENT': {
                 'host': 'your-mongodb-atlas-connection-string',
             }
         }
     }
     ```

Run migrations
   ```bash
   python manage.py migrate
   ```

Start the development server
   ```bash
   python manage.py runserver
   ```

Usage
- Visit: `http://127.0.0.1:8000/`
- Register as a new user
- Add and explore book listings
- Manage your profile



Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you’d like to change.  



License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.


