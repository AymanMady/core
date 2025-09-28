import re
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

def validate_payload(payload):
    if payload.get("phone_numbers") is not None and not isinstance(payload.get("phone_numbers"), list):
        raise ValidationError(_("Invalid phone numbers format. It must be a list."), code='invalid_phone_numbers')
    
    if payload.get("emails") is not None and not isinstance(payload.get("emails"), list):
        raise ValidationError(_("Invalid emails format. It must be a list."), code='invalid_emails')
    
    if payload.get('channels') is not None and not isinstance(payload.get('channels'), list):
        raise ValidationError(_("Invalid channels format. It must be a list."), code='invalid_channels')
    
    return payload


def validate_phone_number(value):
    if re.match(r'^\+222[2-4][0-9]{7}$', value):
        return value
    elif re.match(r'^[2-4][0-9]{7}$', value):
        return '+222' + value
    else:
        raise ValidationError(_("Invalid phone number."), code='invalid_mauritania_phone')


def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(pattern, email):
        return email
    else:
        raise ValidationError(_("Invalid email."), code='invalid_email')

def validate_channel(channel):
    if channel.lower() in ['email', 'sms', 'firebase']:
        return channel
    else:
        raise ValidationError(_("Invalid channel."), code='invalid_channel')
