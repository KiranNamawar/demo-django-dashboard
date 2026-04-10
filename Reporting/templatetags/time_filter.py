from django import template


register = template.Library()


@register.filter
def seconds_to_hhmm(value):
    try:
        seconds = int(value)
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        return f"{hours:02d}:{minutes:02d}"
    except ValueError, TypeError:
        return "--:--"
