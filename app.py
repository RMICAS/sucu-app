from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from flask_mail import Mail, Message
from flask_migrate import Migrate
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv
from filters import filters
import random
import string

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-here')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///' + os.path.join(os.path.dirname(os.path.abspath(__file__)), 'instance', 'salon.db'))
app.config['MAIL_SERVER'] = 'mail.sucu.co.za'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME', 'bookings@sucu.co.za')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD', 'Sucubookings#2025')
app.config['MAIL_DEFAULT_SENDER'] = 'bookings@sucu.co.za'

# Initialize extensions
db = SQLAlchemy(app)
migrate = Migrate(app, db)
mail = Mail(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'danger'

# Register the filters blueprint
app.register_blueprint(filters)

def create_test_data():
    """Create test data if the database is empty."""
    try:
        print("\n=== Creating Test Data ===")
        
        # Create staff members
        print("Creating staff members...")
        staff_members = [
            Staff(
                name='Regular',
                email='mathapelo@beautysalon.com'
            ),
            Staff(
                name='VIP',
                email='nina@beautysalon.com'
            )
        ]
        for staff in staff_members:
            db.session.add(staff)
        db.session.commit()
        print(f"Created {len(staff_members)} staff members")
        
        # Create services
        print("\nCreating services...")
        services = [
            # Lash Extensions
            Service(
                name='Classic (Natural Set)',
                category='Lash Extensions',
                duration=120,
                base_price=550.00
            ),
            Service(
                name='Light Volume Set',
                category='Lash Extensions',
                duration=150,
                base_price=750.00
            ),
            Service(
                name='Volume Set (Most popular)',
                category='Lash Extensions',
                duration=180,
                base_price=850.00
            ),
            Service(
                name='Mega Volume Set',
                category='Lash Extensions',
                duration=210,
                base_price=1000.00
            ),
            Service(
                name='Wet Set',
                category='Lash Extensions',
                duration=150,
                base_price=750.00
            ),
            Service(
                name='Glamorous Set',
                category='Lash Extensions',
                duration=180,
                base_price=1100.00
            ),
            
            # Lash Refills
            Service(
                name='Classic Refill',
                category='Lash Refills',
                duration=90,
                base_price=450.00
            ),
            Service(
                name='Light Volume Refill',
                category='Lash Refills',
                duration=120,
                base_price=550.00
            ),
            Service(
                name='Volume Set Refill',
                category='Lash Refills',
                duration=150,
                base_price=600.00
            ),
            Service(
                name='Mega Volume Refill',
                category='Lash Refills',
                duration=180,
                base_price=700.00
            ),
            
            # Add to Appointment
            Service(
                name='Bottom Lashes',
                category='Add to Appointment',
                duration=45,
                base_price=300.00
            ),
            Service(
                name='Lash Removal',
                category='Add to Appointment',
                duration=30,
                base_price=150.00
            ),
            
            # Model Sets
            Service(
                name='Model Lash Set',
                category='Model Sets',
                duration=180,
                base_price=650.00
            ),
            
            # Eyebrows
            Service(
                name='Brow Lamination + Tint',
                category='Eyebrows',
                duration=60,
                base_price=310.00
            ),
            Service(
                name='Brow Tint',
                category='Eyebrows',
                duration=20,
                base_price=90.00
            ),
            Service(
                name='Brow Lamination',
                category='Eyebrows',
                duration=35,
                base_price=250.00
            ),
            Service(
                name='Brows Clean Up',
                category='Eyebrows',
                duration=20,
                base_price=200.00
            ),
            
            # Hair
            Service(
                name='Wig Installation',
                category='Hair',
                duration=120,
                base_price=400.00
            ),
            Service(
                name='Hair Styling',
                category='Hair',
                duration=60,
                base_price=150.00
            ),
            Service(
                name='Hair Coloring',
                category='Hair',
                duration=120,
                base_price=400.00
            ),
            Service(
                name='Wig Customizing',
                category='Hair',
                duration=45,
                base_price=150.00
            ),
            Service(
                name='Hair Treatment',
                category='Hair',
                duration=90,
                base_price=350.00
            ),
            Service(
                name='Wig Making',
                category='Hair',
                duration=180,
                base_price=350.00
            )
        ]
        for service in services:
            db.session.add(service)
        db.session.commit()
        print(f"Created {len(services)} services")
        
        # Create staff services with specific prices
        print("\nCreating staff services...")
        staff_services = [
            # Lash Extensions
            StaffService(staff_id=1, service_id=1, price=550.00),  # Mathapelo - Classic
            StaffService(staff_id=2, service_id=2, price=750.00),  # Nina - Light Volume
            StaffService(staff_id=1, service_id=2, price=650.00),  # Mathapelo - Light Volume
            StaffService(staff_id=2, service_id=3, price=850.00),  # Nina - Volume
            StaffService(staff_id=1, service_id=3, price=750.00),  # Mathapelo - Volume
            StaffService(staff_id=2, service_id=4, price=1000.00), # Nina - Mega Volume
            StaffService(staff_id=1, service_id=4, price=850.00),  # Mathapelo - Mega Volume
            StaffService(staff_id=2, service_id=5, price=750.00),  # Nina - Wet Set
            StaffService(staff_id=1, service_id=5, price=650.00),  # Mathapelo - Wet Set
            StaffService(staff_id=2, service_id=6, price=1100.00), # Nina - Glamorous
            StaffService(staff_id=1, service_id=6, price=900.00),  # Mathapelo - Glamorous
            
            # Lash Refills
            StaffService(staff_id=1, service_id=7, price=450.00),  # Mathapelo - Classic Refill
            StaffService(staff_id=2, service_id=8, price=550.00),  # Nina - Light Volume Refill
            StaffService(staff_id=1, service_id=8, price=500.00),  # Mathapelo - Light Volume Refill
            StaffService(staff_id=2, service_id=9, price=600.00),  # Nina - Volume Refill
            StaffService(staff_id=1, service_id=9, price=550.00),  # Mathapelo - Volume Refill
            StaffService(staff_id=2, service_id=10, price=700.00), # Nina - Mega Volume Refill
            StaffService(staff_id=1, service_id=10, price=600.00), # Mathapelo - Mega Volume Refill
            
            # Add to Appointment
            StaffService(staff_id=2, service_id=11, price=300.00), # Nina - Bottom Lashes
            StaffService(staff_id=1, service_id=11, price=250.00), # Mathapelo - Bottom Lashes
            StaffService(staff_id=2, service_id=12, price=150.00), # Nina - Lash Removal
            StaffService(staff_id=1, service_id=12, price=150.00), # Mathapelo - Lash Removal
            
            # Model Sets
            StaffService(staff_id=2, service_id=13, price=650.00), # Nina - Model Set
            StaffService(staff_id=1, service_id=13, price=650.00), # Mathapelo - Model Set
            
            # Eyebrows
            StaffService(staff_id=1, service_id=14, price=310.00), # Mathapelo - Brow Lamination + Tint
            StaffService(staff_id=1, service_id=15, price=90.00),  # Mathapelo - Brow Tint
            StaffService(staff_id=1, service_id=16, price=250.00), # Mathapelo - Brow Lamination
            StaffService(staff_id=1, service_id=17, price=200.00), # Mathapelo - Brows Clean Up
            
            # Hair
            StaffService(staff_id=1, service_id=18, price=400.00), # Mathapelo - Wig Installation
            StaffService(staff_id=1, service_id=19, price=150.00), # Mathapelo - Hair Styling
            StaffService(staff_id=1, service_id=20, price=400.00), # Mathapelo - Hair Coloring
            StaffService(staff_id=1, service_id=21, price=150.00), # Mathapelo - Wig Customizing
            StaffService(staff_id=1, service_id=22, price=350.00), # Mathapelo - Hair Treatment
            StaffService(staff_id=1, service_id=23, price=350.00)  # Mathapelo - Wig Making
        ]
        
        for staff_service in staff_services:
                db.session.add(staff_service)
        db.session.commit()
        print(f"Created {len(staff_services)} staff services")
        
        print("\n=== Test Data Creation Complete ===")
        
    except Exception as e:
        print(f"\nERROR: Failed to create test data: {str(e)}")
        db.session.rollback()
        raise

def generate_reference_number():
    """Generate a 4-digit reference number."""
    return ''.join(random.choices(string.digits, k=4))

def calculate_discounted_price(price):
    """Calculate 30% discounted price"""
    return price * 0.70

# Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    password = db.Column(db.String(100))
    is_admin = db.Column(db.Boolean, default=False)

class Service(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    duration = db.Column(db.Integer, nullable=False)  # in minutes
    base_price = db.Column(db.Float, nullable=False)

    def get_discounted_price(self):
        """Get the discounted price for this service"""
        return calculate_discounted_price(self.base_price)

class Staff(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

class StaffService(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=False)
    price = db.Column(db.Float, nullable=False)
    staff = db.relationship('Staff', backref='staff_services', lazy=True)
    service = db.relationship('Service', backref='staff_services', lazy=True)

    def get_discounted_price(self):
        """Get the discounted price for this staff service"""
        return calculate_discounted_price(self.price)

class ServiceAddon(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=False)
    addon_service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=False)
    service = db.relationship('Service', foreign_keys=[service_id], backref='available_addons', lazy=True)
    addon_service = db.relationship('Service', foreign_keys=[addon_service_id], backref='addon_for_services', lazy=True)
    __table_args__ = (db.UniqueConstraint('service_id', 'addon_service_id', name='uq_service_addon'),)

class StaffAddon(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=False)
    price = db.Column(db.Float, nullable=False)
    staff = db.relationship('Staff', backref='staff_addons', lazy=True)
    service = db.relationship('Service', backref='staff_addon_services', lazy=True)
    __table_args__ = (db.UniqueConstraint('staff_id', 'service_id', name='uq_staff_addon'),)

class BookingAddon(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(db.Integer, db.ForeignKey('booking.id'), nullable=False)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=False)
    price = db.Column(db.Float, nullable=False)
    
    booking = db.relationship('Booking', backref='booking_addons', lazy=True)
    service = db.relationship('Service', backref='addon_bookings', lazy=True)

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=False)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    start_time = db.Column(db.Time, nullable=False)
    end_time = db.Column(db.Time, nullable=False)
    status = db.Column(db.String(20), default='confirmed')  # confirmed, cancelled, completed
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Add relationships with unique backref names
    service = db.relationship('Service', backref='service_bookings', lazy=True)
    staff_member = db.relationship('Staff', backref='staff_bookings', lazy=True)
    user = db.relationship('User', backref='user_bookings', lazy=True)
    
    # Helper method to get total price (main service + add-ons)
    def get_total_price(self):
        # Get main service price
        staff_service = StaffService.query.filter_by(staff_id=self.staff_id, service_id=self.service_id).first()
        total = staff_service.get_discounted_price() if staff_service else 0
        
        # Add prices of all add-ons
        for addon in self.booking_addons:
            total += calculate_discounted_price(addon.price)
            
        return total
    
    # Helper method to get total duration (main service + add-ons)
    def get_total_duration(self):
        # Get main service duration
        duration = self.service.duration
        
        # Add durations of all add-ons
        for addon in self.booking_addons:
            duration += addon.service.duration
            
        return duration

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Routes
@app.route('/')
def home():
    # Get all unique service categories
    categories = db.session.query(Service.category).distinct().all()
    categories = [category[0] for category in categories]
    return render_template('home.html', categories=categories)

@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    """Admin dashboard overview page"""
    # Get all bookings ordered by date
    bookings = Booking.query.order_by(Booking.date.desc()).all()
    
    # Get today's bookings
    today = datetime.utcnow().date()
    today_bookings = [b for b in bookings if b.date == today]
    
    # Get pending bookings
    pending_bookings = [b for b in bookings if b.status == 'confirmed']
    
    # Calculate total revenue
    total_revenue = sum(
        booking.get_total_price()
        for booking in bookings
        if booking.status != 'cancelled'
    )
    
    # Get recent bookings (last 10)
    recent_bookings = bookings[:10]
    
    return render_template('admin/dashboard.html',
                         total_bookings=len(bookings),
                         today_bookings=today_bookings,
                         pending_bookings=pending_bookings,
                         total_revenue=total_revenue,
                         recent_bookings=recent_bookings)

@app.route('/admin/services')
@login_required
def admin_services():
    """Services management page"""
    services = Service.query.order_by(Service.category, Service.name).all()
    categories = db.session.query(Service.category).distinct().all()
    categories = [c[0] for c in categories if c[0]]
    staff_members = Staff.query.all()
    
    return render_template('admin/services.html',
                         services=services,
                         categories=categories,
                         staff_members=staff_members)

@app.route('/admin/bookings')
@login_required
def admin_bookings():
    """Bookings management page"""
    # Get filter parameters
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    status = request.args.get('status')
    staff_id = request.args.get('staff_id')
    search = request.args.get('search')
    
    # Base query
    query = Booking.query
    
    # Apply filters
    if start_date:
        query = query.filter(Booking.date >= datetime.strptime(start_date, '%Y-%m-%d').date())
    if end_date:
        query = query.filter(Booking.date <= datetime.strptime(end_date, '%Y-%m-%d').date())
    if status:
        query = query.filter(Booking.status == status)
    if staff_id:
        query = query.filter(Booking.staff_id == staff_id)
    if search:
        query = query.join(User).filter(
            db.or_(
                User.first_name.ilike(f'%{search}%'),
                User.last_name.ilike(f'%{search}%'),
                User.email.ilike(f'%{search}%')
            )
        )
    
    # Get bookings ordered by date
    bookings = query.order_by(Booking.date.desc()).all()
    staff_members = Staff.query.all()
    
    return render_template('admin/bookings.html',
                         bookings=bookings,
                         staff_members=staff_members)

@app.route('/admin/services/<int:service_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_service_page(service_id):
    """Edit service page"""
    service = Service.query.get_or_404(service_id)
    
    if request.method == 'POST':
        try:
            service.name = request.form.get('name')
            service.category = request.form.get('category')
            service.duration = int(request.form.get('duration'))
            service.base_price = float(request.form.get('base_price'))
            
            # Handle staff pricing
            for staff in Staff.query.all():
                staff_id = staff.id
                enabled_key = f'staff_enabled_{staff_id}'
                price_key = f'staff_price_{staff_id}'
                
                if enabled_key in request.form:
                    price = float(request.form.get(price_key, service.base_price))
                    staff_service = StaffService.query.filter_by(
                        staff_id=staff_id,
                        service_id=service_id
                    ).first()
                    
                    if staff_service:
                        staff_service.price = price
                    else:
                        staff_service = StaffService(
                            staff_id=staff_id,
                            service_id=service_id,
                            price=price
                        )
                        db.session.add(staff_service)
                else:
                    StaffService.query.filter_by(
                        staff_id=staff_id,
                        service_id=service_id
                    ).delete()
            
            db.session.commit()
            flash('Service updated successfully!', 'success')
            return redirect(url_for('admin_services'))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating service: {str(e)}', 'danger')
    
    # Get staff pricing
    staff_pricing = {}
    for staff_service in service.staff_services:
        staff_pricing[staff_service.staff_id] = staff_service.price
    
    return render_template('admin/edit_service.html',
                         service=service,
                         staff_pricing=staff_pricing)

@app.route('/admin/bookings/<int:booking_id>')
@login_required
def view_booking(booking_id):
    """View booking details"""
    booking = Booking.query.get_or_404(booking_id)
    return render_template('admin/view_booking.html', booking=booking)

@app.route('/admin/bookings/<int:booking_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_booking(booking_id):
    """Edit booking details"""
    booking = Booking.query.get_or_404(booking_id)
    
    if request.method == 'POST':
        try:
            booking.date = datetime.strptime(request.form.get('date'), '%Y-%m-%d').date()
            booking.start_time = datetime.strptime(request.form.get('time'), '%H:%M').time()
            booking.staff_id = request.form.get('staff_id')
            booking.status = request.form.get('status')
            booking.notes = request.form.get('notes')
            
            # Recalculate end time
            end_time = (datetime.combine(booking.date, booking.start_time) + 
                      timedelta(minutes=booking.service.duration)).time()
            booking.end_time = end_time
            
            db.session.commit()
            flash('Booking updated successfully!', 'success')
            return redirect(url_for('admin_bookings'))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating booking: {str(e)}', 'danger')
    
    staff_members = Staff.query.all()
    return render_template('admin/edit_booking.html',
                         booking=booking,
                         staff_members=staff_members)

@app.route('/admin/staff-addons', methods=['GET', 'POST'])
def admin_staff_addons():
    # Temporarily disabled login check
    # if 'user_id' in session:
    #     user = User.query.get(session['user_id'])
    #     if not user or not user.is_admin:
    #         flash('You do not have permission to access this page', 'danger')
    #         return redirect(url_for('index'))
    # else:
    #     flash('Please log in to access this page', 'danger')
    #     return redirect(url_for('login'))
    if request.method == 'POST':
        staff_id = request.form.get('staff_id')
        service_id = request.form.get('service_id')
        price = request.form.get('price')
        
        if staff_id and service_id and price:
            # Check if this staff add-on already exists
            existing = StaffAddon.query.filter_by(staff_id=staff_id, service_id=service_id).first()
            
            if existing:
                # Update existing
                existing.price = float(price)
                flash('Staff add-on updated successfully!', 'success')
            else:
                # Create new
                staff_addon = StaffAddon(
                    staff_id=staff_id,
                    service_id=service_id,
                    price=float(price)
                )
                db.session.add(staff_addon)
                flash('Staff add-on added successfully!', 'success')
                
            db.session.commit()
        else:
            flash('All fields are required!', 'danger')
            
        return redirect(url_for('admin_staff_addons'))
    
    # GET request - show the staff add-ons admin page
    staff_members = Staff.query.all()
    services = Service.query.all()
    staff_addons = StaffAddon.query.all()
    
    # Get full details for display
    addon_details = []
    for addon in staff_addons:
        staff = Staff.query.get(addon.staff_id)
        service = Service.query.get(addon.service_id)
        if staff and service:
            addon_details.append({
                'id': addon.id,
                'staff_name': f"{staff.first_name} {staff.last_name}",
                'service_name': service.name,
                'price': addon.price,
                'staff_id': staff.id,
                'service_id': service.id
            })
    
    return render_template('admin/staff_addons.html', 
                           staff_members=staff_members, 
                           services=services, 
                           staff_addons=addon_details)

@app.route('/admin/staff-addons/delete/<int:addon_id>', methods=['POST'])
def delete_staff_addon(addon_id):
    # Temporarily disabled login check
    # if 'user_id' in session:
    #     user = User.query.get(session['user_id'])
    #     if not user or not user.is_admin:
    #         flash('You do not have permission to access this page', 'danger')
    #         return redirect(url_for('index'))
    # else:
    #     flash('Please log in to access this page', 'danger')
    #     return redirect(url_for('login'))
    staff_addon = StaffAddon.query.get_or_404(addon_id)
    db.session.delete(staff_addon)
    db.session.commit()
    flash('Staff add-on deleted successfully!', 'success')
    return redirect(url_for('admin_staff_addons'))

@app.route('/services/<category>')
def services(category):
    from urllib.parse import unquote
    
    # Decode URL-encoded category name
    decoded_category = unquote(category)
    
    # Try case-insensitive search first
    services = Service.query.filter(
        db.func.lower(Service.category) == db.func.lower(decoded_category)
    ).all()
    
    # If no results, try exact match as fallback
    if not services:
        services = Service.query.filter_by(category=decoded_category).all()
    
    # Filter out 'Bottom Lashes' and 'Lash Removal' from Lash Refills
    if decoded_category.lower() == 'lash refills':
        services = [s for s in services if s.name not in ['Bottom Lashes', 'Lash Removal']]
    
    # Debug print
    print(f"Services for category {decoded_category} (from URL: {category}):", [s.name for s in services])
    
    return render_template('services.html', services=services, category=decoded_category)

# API endpoint to get available add-ons for a service
@app.route('/api/service/<int:service_id>/staff/<int:staff_id>/addons', methods=['GET'])
def get_staff_service_addons(service_id, staff_id):
    # First check if this staff offers the main service
    staff_service = StaffService.query.filter_by(service_id=service_id, staff_id=staff_id).first()
    if not staff_service:
        return jsonify({'error': 'Staff does not offer this service'}), 400
    
    # Find staff-specific add-ons first
    staff_addons = StaffAddon.query.filter_by(staff_id=staff_id).all()
    staff_addon_service_ids = [addon.service_id for addon in staff_addons]
    
    # Find all add-ons available for this service
    addon_relationships = ServiceAddon.query.filter_by(service_id=service_id).all()
    
    if not addon_relationships and not staff_addons:
        return jsonify([])
    
    addons = []
    # Process service add-ons
    for relation in addon_relationships:
        addon_service = Service.query.get(relation.addon_service_id)
        if addon_service:
            # Check if this addon is staff-specific
            staff_addon = next((addon for addon in staff_addons 
                               if addon.service_id == addon_service.id), None)
            
            price = staff_addon.price if staff_addon else addon_service.base_price
            
            addons.append({
                'id': addon_service.id,
                'name': addon_service.name,
                'duration': addon_service.duration,
                'price': price,
                'formatted_duration': f"{addon_service.duration} minutes",
                'staff_specific': staff_addon is not None
            })
    
    # Add any staff-specific add-ons that aren't already in the service add-ons
    for staff_addon in staff_addons:
        # Skip if this addon is already included from service add-ons
        if any(addon['id'] == staff_addon.service_id for addon in addons):
            continue
            
        addon_service = Service.query.get(staff_addon.service_id)
        if addon_service:
            addons.append({
                'id': addon_service.id,
                'name': addon_service.name,
                'duration': addon_service.duration,
                'price': staff_addon.price,
                'formatted_duration': f"{addon_service.duration} minutes",
                'staff_specific': True
            })
    
    return jsonify(addons)

@app.route('/api/service/<int:service_id>/addons', methods=['GET'])
@login_required
def get_service_addons(service_id):
    """Get available add-ons for a service"""
    service = Service.query.get_or_404(service_id)
    addons = ServiceAddon.query.filter_by(service_id=service_id).all()
    
    addon_list = []
    for addon in addons:
        addon_service = Service.query.get(addon.addon_service_id)
        if addon_service:
            addon_list.append({
                'id': addon_service.id,
                'name': addon_service.name,
                'duration': addon_service.duration,
                'base_price': addon_service.base_price
            })
    
    return jsonify(addon_list)

@app.route('/booking/<int:service_id>', methods=['GET', 'POST'])
def booking(service_id):
    if request.method == 'POST':
        try:
            # Get form data
            first_name = request.form.get('first_name')
            last_name = request.form.get('last_name')
            email = request.form.get('email')
            phone = request.form.get('phone')
            notes = request.form.get('notes')
            staff_id = request.form.get('staff_id')
            date = datetime.strptime(request.form.get('date'), '%Y-%m-%d').date()
            start_time = datetime.strptime(request.form.get('time'), '%H:%M').time()
            
            # Get selected add-ons (multiple values with same name)
            selected_addon_ids = request.form.getlist('addon_service')
            
            # Calculate total duration and end time
            service = Service.query.get_or_404(service_id)
            total_duration = service.duration
            
            # Create or get user
            user = User.query.filter_by(email=email).first()
            if not user:
                user = User(
                    email=email,
                    first_name=first_name,
                    last_name=last_name,
                    phone=phone
                )
                db.session.add(user)
                db.session.commit()
            
            # Add durations of all selected add-ons
            selected_addons = []
            if selected_addon_ids:
                for addon_id in selected_addon_ids:
                    addon_service = Service.query.get(int(addon_id))
                    if addon_service:
                        total_duration += addon_service.duration
                        selected_addons.append(addon_service)
            
            # Calculate end time based on total duration
            end_time = (datetime.combine(date, start_time) + timedelta(minutes=total_duration)).time()
            
            # Create booking
            booking = Booking(
                user_id=user.id,
                service_id=service_id,
                staff_id=staff_id,
                date=date,
                start_time=start_time,
                end_time=end_time,
                status='pending',
                notes=notes
            )
            db.session.add(booking)
            db.session.commit()
            
            # Get staff service price
            staff_service = StaffService.query.filter_by(
                staff_id=staff_id,
                service_id=service_id
            ).first()
            if not staff_service:
                raise ValueError(f"No price found for staff {staff_id} and service {service_id}")
            
            # Add booking add-ons
            for addon_id in selected_addon_ids:
                addon_service = Service.query.get(int(addon_id))
                if addon_service:
                    booking_addon = BookingAddon(
                        booking_id=booking.id,
                        service_id=addon_service.id,
                        price=addon_service.base_price
                    )
                    db.session.add(booking_addon)
            
            db.session.commit()
            
            # Generate reference number
            reference_number = generate_reference_number()
            
            # Get staff member details
            staff_member = Staff.query.get(staff_id)
            if not staff_member:
                raise ValueError(f"Staff member with ID {staff_id} not found")
            
            try:
                # Send email to client
                client_msg = Message(
                    subject='Sucu Booking Details',
                    recipients=[email]
                )
                client_msg.html = render_template(
                    'email/client_booking.html',
                    booking=booking,
                    service=service,
                    staff_member=staff_member,
                    staff_service=staff_service,
                    reference_number=reference_number,
                    first_name=first_name
                )
                mail.send(client_msg)
                
                # Send email to salon owner
                owner_msg = Message(
                    subject='New Booking Received',
                    recipients=[app.config['MAIL_DEFAULT_SENDER']]
                )
                owner_msg.html = render_template(
                    'email/owner_booking.html',
                    booking=booking,
                    service=service,
                    staff_member=staff_member,
                    staff_service=staff_service,
                    reference_number=reference_number,
                    client_name=f"{first_name} {last_name}",
                    client_email=email,
                    client_phone=phone
                )
                mail.send(owner_msg)
            except Exception as email_error:
                print(f"Error sending emails: {str(email_error)}")
                # Continue with the booking even if email fails
                flash('Booking created but there was an error sending confirmation emails. Please contact support.', 'warning')
            
            # Redirect to payment page
            return render_template('payment.html', 
                                booking=booking,
                                reference_number=reference_number,
                                staff_service=staff_service)
            
        except ValueError as ve:
            print(f"Validation error: {str(ve)}")
            flash(f'Error: {str(ve)}', 'danger')
            return redirect(url_for('booking', service_id=service_id))
        except Exception as e:
            print(f"Error creating booking: {str(e)}")
            print(f"Error type: {type(e)}")
            import traceback
            print(f"Traceback: {traceback.format_exc()}")
            flash(f'Error creating booking: {str(e)}', 'danger')
            return redirect(url_for('booking', service_id=service_id))
    
    # GET request - show booking form
    service = Service.query.get_or_404(service_id)
    staff_services = StaffService.query.filter_by(service_id=service_id).all()
    return render_template('booking.html', service=service, staff_services=staff_services)

from functools import wraps

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to access this page', 'danger')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            return redirect(url_for('login'))
        
        if not current_user.is_admin:
            flash('You do not have permission to access this page', 'danger')
            return redirect(url_for('home'))
            
        return f(*args, **kwargs)
    return decorated_function

@app.route('/admin')
@login_required
@admin_required
def admin():
    """Redirect to the new admin dashboard"""
    return redirect(url_for('admin_dashboard'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('admin_dashboard'))
        
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        
        if user and user.password == password:
            login_user(user)
            next_page = request.args.get('next')
            if not next_page or not next_page.startswith('/'):
                next_page = url_for('admin_dashboard')
            return redirect(next_page)
            
        flash('Invalid email or password.', 'danger')
        
    return render_template('admin/login.html')

# Add a new route to get bookings for AJAX updates
@app.route('/api/bookings/refresh')
@login_required
def refresh_bookings():
    if not current_user.is_admin:
        return jsonify({'error': 'Unauthorized'}), 403
        
    bookings = Booking.query.order_by(Booking.date.desc()).all()
    today = datetime.utcnow().date()
    today_bookings = [b for b in bookings if b.date == today]
    pending_bookings = [b for b in bookings if b.status == 'confirmed']
    
    booking_data = []
    for booking in bookings:
        booking_data.append({
            'id': booking.id,
            'user': {
                'first_name': booking.user.first_name,
                'last_name': booking.user.last_name,
                'email': booking.user.email
            },
            'service': booking.service.name,
            'staff': booking.staff_member.name,
            'date': booking.date.strftime('%Y-%m-%d'),
            'start_time': booking.start_time.strftime('%H:%M'),
            'end_time': booking.end_time.strftime('%H:%M'),
            'status': booking.status
        })
    
    return jsonify({
        'bookings': booking_data,
        'today_count': len(today_bookings),
        'pending_count': len(pending_bookings)
    })

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))

# Debug route removed for production security

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        try:
            # Get form data
            name = request.form.get('name')
            email = request.form.get('email')
            subject = request.form.get('subject')
            message = request.form.get('message')
            
            # Create email message
            msg = Message(
                subject=f'Contact Form: {subject}',
                recipients=[app.config['MAIL_DEFAULT_SENDER']]
            )
            msg.body = f"""
            New contact form submission:
            
            From: {name} ({email})
            Subject: {subject}
            
            Message:
            {message}
            """
            
            # Send email
            mail.send(msg)
            
            flash('Thank you for your message! We will get back to you soon.', 'success')
            return redirect(url_for('contact'))
            
        except Exception as e:
            print(f"Error sending contact form: {str(e)}")
            flash('Sorry, there was an error sending your message. Please try again later.', 'danger')
            return redirect(url_for('contact'))
    
    return render_template('contact.html')

# Service Management Routes
@app.route('/api/services/<int:service_id>')
@login_required
def get_service(service_id):
    """API endpoint to get service details"""
    service = Service.query.get_or_404(service_id)
    
    # Format duration using the filter
    from filters import format_duration
    
    # Get staff pricing for this service
    staff_services = StaffService.query.filter_by(service_id=service_id).all()
    staff_prices = []
    
    for staff_service in staff_services:
        staff_prices.append({
            'staff_id': staff_service.staff_id,
            'staff_name': staff_service.staff.name,
            'price': staff_service.price
        })
    
    return {
        'id': service.id,
        'name': service.name,
        'category': service.category,
        'duration': service.duration,
        'duration_formatted': format_duration(service.duration),
        'base_price': service.base_price,
        'staff_prices': staff_prices
    }

@app.route('/add_service', methods=['POST'])
@login_required
@admin_required
def add_service():
    """Add a new service"""
    try:
        name = request.form.get('name')
        category = request.form.get('category')
        duration = int(request.form.get('duration'))
        base_price = float(request.form.get('base_price'))
        
        # Handle new category
        if category == 'new':
            category = request.form.get('new_category')
            if not category:
                flash('Please provide a name for the new category', 'danger')
                return redirect(url_for('admin_services'))
        
        # Create new service
        new_service = Service(
            name=name,
            category=category,
            duration=duration,
            base_price=base_price
        )
        db.session.add(new_service)
        db.session.flush()  # Get the new service ID without committing
        
        # Process staff-specific pricing
        for staff in Staff.query.all():
            staff_id = staff.id
            enabled_key = f'staff_enabled_{staff_id}'
            price_key = f'staff_price_{staff_id}'
            
            # Check if this staff is enabled for this service
            if enabled_key in request.form:
                # Get staff-specific price or default to base price
                try:
                    price = float(request.form.get(price_key, base_price))
                except (ValueError, TypeError):
                    price = base_price
                
                staff_service = StaffService(
                    staff_id=staff_id,
                    service_id=new_service.id,
                    price=price
                )
                db.session.add(staff_service)
        
        db.session.commit()
        flash(f'Service "{name}" has been added successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error adding service: {str(e)}', 'danger')
    
    return redirect(url_for('admin_services'))

@app.route('/edit_service', methods=['POST'])
@login_required
@admin_required
def edit_service():
    """Edit an existing service"""
    try:
        service_id = request.form.get('service_id')
        service = Service.query.get_or_404(service_id)
        
        service.name = request.form.get('name')
        
        # Handle category
        category = request.form.get('category')
        if category == 'new':
            category = request.form.get('new_category')
            if not category:
                flash('Please provide a name for the new category', 'danger')
                return redirect(url_for('admin_services'))
        service.category = category
        
        service.duration = int(request.form.get('duration'))
        service.base_price = float(request.form.get('base_price'))
        
        # Get all staff members
        all_staff = Staff.query.all()
        staff_ids = [staff.id for staff in all_staff]
        
        # First, collect the staff IDs that are enabled for this service
        enabled_staff_ids = []
        for staff_id in staff_ids:
            if f'staff_enabled_{staff_id}' in request.form:
                enabled_staff_ids.append(staff_id)
        
        # Get existing StaffService records
        existing_staff_services = {ss.staff_id: ss for ss in StaffService.query.filter_by(service_id=service_id).all()}
        
        # Process each staff member
        for staff_id in staff_ids:
            price_key = f'staff_price_{staff_id}'
            
            # Check if this staff is enabled for this service
            if staff_id in enabled_staff_ids:
                # Get staff-specific price or default to base price
                try:
                    price = float(request.form.get(price_key, service.base_price))
                except (ValueError, TypeError):
                    price = service.base_price
                
                # Update or create StaffService record
                if staff_id in existing_staff_services:
                    # Update existing record
                    existing_staff_services[staff_id].price = price
                else:
                    # Create new record
                    new_staff_service = StaffService(
                        staff_id=staff_id,
                        service_id=service_id,
                        price=price
                    )
                    db.session.add(new_staff_service)
            else:
                # Remove any existing StaffService record for this staff
                if staff_id in existing_staff_services:
                    db.session.delete(existing_staff_services[staff_id])
        
        db.session.commit()
        flash(f'Service "{service.name}" has been updated!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error updating service: {str(e)}', 'danger')
    
    return redirect(url_for('admin_services'))

@app.route('/admin/services/<int:service_id>/delete', methods=['POST'])
@login_required
def delete_service_admin(service_id):
    """Delete service from admin interface"""
    try:
        service = Service.query.get_or_404(service_id)
        db.session.delete(service)
        db.session.commit()
        flash('Service deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting service: {str(e)}', 'danger')
    
    return redirect(url_for('admin_services'))

# Booking API endpoints
@app.route('/api/bookings/<int:booking_id>')
@login_required
def get_booking(booking_id):
    """API endpoint to get booking details"""
    booking = Booking.query.get_or_404(booking_id)
    
    return {
        'id': booking.id,
        'user_id': booking.user_id,
        'user_name': f"{booking.user.first_name} {booking.user.last_name}",
        'service_id': booking.service_id,
        'service_name': booking.service.name,
        'staff_id': booking.staff_id,
        'staff_name': booking.staff_member.name,
        'date': booking.date.strftime('%Y-%m-%d'),
        'start_time': booking.start_time.strftime('%H:%M'),
        'end_time': booking.end_time.strftime('%H:%M'),
        'status': booking.status,
        'notes': booking.notes or ''
    }

@app.route('/api/bookings/<int:booking_id>', methods=['POST'])
@login_required
def update_booking(booking_id):
    """API endpoint to update a booking"""
    try:
        booking = Booking.query.get_or_404(booking_id)
        data = request.json
        
        if 'date' in data:
            booking.date = datetime.strptime(data['date'], '%Y-%m-%d').date()
        
        if 'time' in data:
            booking.start_time = datetime.strptime(data['time'], '%H:%M').time()
            # Recalculate end time
            end_time = (datetime.combine(booking.date, booking.start_time) + 
                      timedelta(minutes=booking.service.duration)).time()
            booking.end_time = end_time
        
        if 'staff_id' in data:
            booking.staff_id = data['staff_id']
        
        if 'status' in data:
            booking.status = data['status']
        
        db.session.commit()
        return {'success': True, 'message': 'Booking updated successfully'}
    except Exception as e:
        db.session.rollback()
        return {'success': False, 'message': str(e)}

@app.route('/api/bookings/<int:booking_id>/cancel', methods=['POST'])
@login_required
def cancel_booking(booking_id):
    """API endpoint to cancel a booking"""
    try:
        booking = Booking.query.get_or_404(booking_id)
        booking.status = 'cancelled'
        db.session.commit()
        return {'success': True, 'message': 'Booking cancelled successfully'}
    except Exception as e:
        db.session.rollback()
        return {'success': False, 'message': str(e)}

@app.route('/admin/staff')
@login_required
@admin_required
def admin_staff():
    """Staff management page"""
    staff_members = Staff.query.all()
    return render_template('admin/staff.html', staff_members=staff_members)

@app.route('/admin/staff/add', methods=['POST'])
@login_required
@admin_required
def add_staff():
    """Add new staff member"""
    name = request.form.get('name')
    email = request.form.get('email')
    
    if not name or not email:
        flash('Name and email are required', 'danger')
        return redirect(url_for('admin_staff'))
    
    if Staff.query.filter_by(email=email).first():
        flash('Email already registered', 'danger')
        return redirect(url_for('admin_staff'))
    
    staff = Staff(name=name, email=email)
    db.session.add(staff)
    db.session.commit()
    
    flash('Staff member added successfully', 'success')
    return redirect(url_for('admin_staff'))

@app.route('/admin/staff/<int:staff_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_staff(staff_id):
    """Edit staff member"""
    staff = Staff.query.get_or_404(staff_id)
    services = Service.query.all()
    
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        
        if not name or not email:
            flash('Name and email are required', 'danger')
            return redirect(url_for('edit_staff', staff_id=staff_id))
        
        existing_staff = Staff.query.filter(Staff.email == email, Staff.id != staff_id).first()
        if existing_staff:
            flash('Email already registered to another staff member', 'danger')
            return redirect(url_for('edit_staff', staff_id=staff_id))
        
        staff.name = name
        staff.email = email
        db.session.commit()
        
        flash('Staff information updated successfully', 'success')
        return redirect(url_for('admin_staff'))
    
    return render_template('admin/edit_staff.html', staff=staff, services=services)

@app.route('/admin/staff/<int:staff_id>/services', methods=['POST'])
@login_required
@admin_required
def update_staff_services(staff_id):
    staff = Staff.query.get_or_404(staff_id)
    selected_services = request.form.getlist('services')
    prices = request.form.getlist('prices')
    
    # Clear existing services
    staff.staff_services = []
    
    # Add selected services with their prices
    for service_id, price in zip(selected_services, prices):
        if service_id and price:
            staff_service = StaffService(
                staff_id=staff.id,
                service_id=int(service_id),
                price=float(price)
            )
            db.session.add(staff_service)
    
    db.session.commit()
    flash('Staff services updated successfully', 'success')
    return redirect(url_for('edit_staff', staff_id=staff_id))

@app.route('/admin/staff/<int:staff_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_staff(staff_id):
    """Delete staff member"""
    staff = Staff.query.get_or_404(staff_id)
    
    # Check if staff has any bookings
    if staff.staff_bookings:
        flash('Cannot delete staff member with existing bookings', 'danger')
        return redirect(url_for('admin_staff'))
    
    # Delete staff services
    StaffService.query.filter_by(staff_id=staff_id).delete()
    
    # Delete staff member
    db.session.delete(staff)
    db.session.commit()
    
    flash('Staff member deleted successfully', 'success')
    return redirect(url_for('admin_staff'))

@app.route('/api/staff/<int:staff_id>/availability')
@login_required
def get_staff_availability(staff_id):
    """Get staff availability for a specific date"""
    date = request.args.get('date')
    if not date:
        return jsonify({'error': 'Date is required'}), 400
    
    try:
        date = datetime.strptime(date, '%Y-%m-%d').date()
    except ValueError:
        return jsonify({'error': 'Invalid date format'}), 400
    
    # Get all bookings for the staff member on the specified date
    bookings = Booking.query.filter_by(
        staff_id=staff_id,
        date=date
    ).all()
    
    # Convert bookings to time slots
    booked_slots = []
    for booking in bookings:
        booked_slots.append({
            'start': booking.start_time.strftime('%H:%M'),
            'end': booking.end_time.strftime('%H:%M')
        })
    
    return jsonify({
        'booked_slots': booked_slots
    })

if __name__ == '__main__':
    print("\n=== Starting Application ===")
    print("Checking database...")
    
    with app.app_context():
        # Check if database exists
        db_exists = os.path.exists('salon.db')
        print(f"Database exists: {db_exists}")
        
        # Create tables
        print("Creating database tables...")
        db.create_all()
        
        # Check if we need to create test data
        user_count = User.query.count()
        print(f"Current user count: {user_count}")
        
        # Check if test data needs to be created
        if not Service.query.first() or not Staff.query.first():
            print("No data found, creating test data...")
            create_test_data()
            
        # Create admin user if it doesn't exist
        admin_user = User.query.filter_by(email='admin@sucu.co.za').first()
        if not admin_user:
            print("Creating admin user...")
            admin_user = User(
                email='admin@sucu.co.za',
                first_name='Admin',
                last_name='User',
                phone='0000000000',
                password='SucuAdmin2025',
                is_admin=True
            )
            db.session.add(admin_user)
            db.session.commit()
            print("Admin user created successfully.")
        else:
            print("Test data already exists, skipping creation")
            
        # Verify data was created
        print("\n=== Verifying Database Contents ===")
        print(f"Users: {User.query.count()}")
        print(f"Services: {Service.query.count()}")
        print(f"Staff: {Staff.query.count()}")
        print(f"Staff Services: {StaffService.query.count()}")
        print(f"Bookings: {Booking.query.count()}")
        
        # Print booking details if any exist
        bookings = Booking.query.all()
        if bookings:
            print("\nBooking Details:")
            for booking in bookings:
                print(f"- Booking #{booking.id}: {booking.date} {booking.start_time}-{booking.end_time} ({booking.status})")
        else:
            print("\nNo bookings found in database")
    
    # For cPanel Python App
    app.run()