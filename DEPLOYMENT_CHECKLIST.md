# Deployment Checklist for Python cPanel

## ✅ Pre-Deployment Checklist

### 1. **Environment Variables**
Create a `.env` file in your cPanel with these variables:
```
SECRET_KEY=your-secure-secret-key-here
DATABASE_URL=sqlite:///instance/salon.db
MAIL_USERNAME=bookings@sucu.co.za
MAIL_PASSWORD=your-email-password
FLASK_ENV=production
FLASK_DEBUG=False
```

### 2. **File Structure** ✅
- `passenger_wsgi.py` - WSGI entry point ✅
- `requirements.txt` - Dependencies ✅
- `app.py` - Main application ✅
- `static/` - Static files ✅
- `templates/` - Templates ✅
- `.htaccess` - URL rewriting ✅

### 3. **Security Fixes Applied** ✅
- ✅ Removed hardcoded credentials
- ✅ Removed debug route
- ✅ Updated database path for production
- ✅ Fixed deprecated `imp` module

### 4. **Database Setup**
- SQLite database will be created automatically
- Admin user will be created: `admin@sucu.co.za` / `SucuAdmin2025`
- Test data will be populated on first run

## 🚀 Deployment Steps

### 1. **Upload Files**
Upload all files to your cPanel Python app directory:
- `app.py`
- `passenger_wsgi.py`
- `requirements.txt`
- `filters.py`
- `static/` folder
- `templates/` folder
- `migrations/` folder

### 2. **Install Dependencies**
In cPanel Python App:
- Go to "Setup Python App"
- Install requirements: `pip install -r requirements.txt`

### 3. **Set Environment Variables**
In cPanel Python App settings:
- Add all environment variables from the checklist above

### 4. **Database Migration**
Run database migrations:
```bash
flask db upgrade
```

### 5. **Test Application**
- Visit your domain to ensure the app loads
- Test admin login: `admin@sucu.co.za` / `SucuAdmin2025`

## 🔧 Troubleshooting

### Common Issues:
1. **Module not found errors**: Ensure all dependencies are installed
2. **Database errors**: Check file permissions for SQLite database
3. **Email not working**: Verify SMTP credentials in environment variables
4. **Static files not loading**: Check `.htaccess` configuration

### Logs:
- Check error logs in cPanel
- Application logs will be in `stderr.log`

## 📝 Post-Deployment

1. **Change Admin Password**: Change the default admin password
2. **Configure Email**: Test email functionality
3. **SSL Certificate**: Ensure HTTPS is enabled
4. **Backup**: Set up regular database backups

## 🔒 Security Notes

- ✅ Debug routes removed
- ✅ Hardcoded credentials moved to environment variables
- ✅ Admin authentication implemented
- ⚠️ Consider implementing rate limiting
- ⚠️ Consider adding CSRF protection
- ⚠️ Consider implementing password hashing (currently plain text)

Your application is now ready for deployment on Python cPanel! 