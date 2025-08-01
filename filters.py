from flask import Blueprint

filters = Blueprint('filters', __name__)

@filters.app_template_filter('status_color')
def status_color(status):
    """Return Bootstrap background color class based on booking status."""
    status_colors = {
        'confirmed': 'success',
        'cancelled': 'danger',
        'completed': 'info'
    }
    return status_colors.get(status.lower(), 'secondary')

@filters.app_template_filter('format_duration')
def format_duration(minutes):
    """Convert minutes to a readable hours and minutes format."""
    if not minutes:
        return '0 minutes'
    
    hours, mins = divmod(minutes, 60)
    
    if hours == 0:
        return f'{mins} minutes'
    elif mins == 0:
        return f'{hours} hour' if hours == 1 else f'{hours} hours'
    else:
        hour_text = f'{hours} hour' if hours == 1 else f'{hours} hours'
        min_text = f'{mins} minute' if mins == 1 else f'{mins} minutes'
        return f'{hour_text} {min_text}'