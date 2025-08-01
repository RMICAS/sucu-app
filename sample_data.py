from app import app, db, User, Service, Staff, StaffService
from datetime import datetime, timedelta

def create_sample_data():
    # Create admin user
    admin = User(
        email='admin@beautysalon.com',
        first_name='Admin',
        last_name='User',
        phone='1234567890'
    )
    db.session.add(admin)

    # Create services
    services = [
        Service(name='Haircut', category='Hair', duration=60, base_price=50.00),
        Service(name='Hair Coloring', category='Hair', duration=120, base_price=100.00),
        Service(name='Manicure', category='Nails', duration=45, base_price=35.00),
        Service(name='Pedicure', category='Nails', duration=60, base_price=45.00),
        Service(name='Facial', category='Skin', duration=90, base_price=80.00),
        Service(name='Massage', category='Wellness', duration=60, base_price=70.00)
    ]
    db.session.add_all(services)

    # Create staff members
    staff_members = [
        Staff(name='Sarah Johnson', email='sarah@beautysalon.com'),
        Staff(name='Michael Brown', email='michael@beautysalon.com'),
        Staff(name='Emma Wilson', email='emma@beautysalon.com'),
        Staff(name='David Lee', email='david@beautysalon.com')
    ]
    db.session.add_all(staff_members)

    # Create staff services
    staff_services = [
        # Sarah's services
        StaffService(staff=staff_members[0], service=services[0], price=55.00),  # Haircut
        StaffService(staff=staff_members[0], service=services[1], price=110.00),  # Hair Coloring
        StaffService(staff=staff_members[0], service=services[4], price=85.00),  # Facial

        # Michael's services
        StaffService(staff=staff_members[1], service=services[0], price=50.00),  # Haircut
        StaffService(staff=staff_members[1], service=services[1], price=100.00),  # Hair Coloring
        StaffService(staff=staff_members[1], service=services[5], price=75.00),  # Massage

        # Emma's services
        StaffService(staff=staff_members[2], service=services[2], price=40.00),  # Manicure
        StaffService(staff=staff_members[2], service=services[3], price=50.00),  # Pedicure
        StaffService(staff=staff_members[2], service=services[4], price=80.00),  # Facial

        # David's services
        StaffService(staff=staff_members[3], service=services[2], price=35.00),  # Manicure
        StaffService(staff=staff_members[3], service=services[3], price=45.00),  # Pedicure
        StaffService(staff=staff_members[3], service=services[5], price=70.00),  # Massage
    ]
    db.session.add_all(staff_services)

    # Commit all changes
    db.session.commit()

if __name__ == '__main__':
    with app.app_context():
        create_sample_data()
        print("Sample data created successfully!") 