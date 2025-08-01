# Beauty Salon Booking System

A comprehensive web-based booking system for beauty salons, built with Flask and SQLite.

## Features

- Multi-step booking process
- Service categories and staff management
- Real-time availability checking
- Double-booking prevention
- Admin panel for booking management
- Email notifications
- Payment integration (Payfast)
- Responsive design

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd beauty-salon-booking
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root with the following variables:
```
SECRET_KEY=your-secret-key-here
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-specific-password
MAIL_DEFAULT_SENDER=your-email@gmail.com
```

5. Initialize the database:
```bash
flask db init
flask db migrate
flask db upgrade
```

## Running the Application

1. Start the development server:
```bash
flask run
```

2. Access the application at `http://localhost:5000`

## Admin Access

1. Create an admin user through the Flask shell:
```bash
flask shell
>>> from app import db, User
>>> admin = User(email='admin@example.com', first_name='Admin', last_name='User', phone='1234567890')
>>> admin.set_password('your-password')
>>> db.session.add(admin)
>>> db.session.commit()
```

2. Access the admin panel at `/admin`

## Project Structure

```
beauty-salon-booking/
├── app.py              # Main application file
├── requirements.txt    # Project dependencies
├── .env               # Environment variables
├── templates/         # HTML templates
│   ├── base.html
│   ├── home.html
│   ├── services.html
│   ├── booking.html
│   └── admin.html
└── static/           # Static files (CSS, JS, images)
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details. 