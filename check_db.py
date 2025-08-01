from app import app, db, Service, Staff, StaffService

def check_database():
    print("\nChecking Services:")
    services = Service.query.all()
    if services:
        for service in services:
            print(f"- {service.name} ({service.category}): ${service.base_price}")
    else:
        print("No services found in database")

    print("\nChecking Staff:")
    staff = Staff.query.all()
    if staff:
        for member in staff:
            print(f"- {member.name}")
    else:
        print("No staff found in database")

    print("\nChecking Staff Services:")
    staff_services = StaffService.query.all()
    if staff_services:
        for ss in staff_services:
            print(f"- {ss.staff.name} offers {ss.service.name} for ${ss.price}")
    else:
        print("No staff services found in database")

if __name__ == '__main__':
    with app.app_context():
        check_database() 