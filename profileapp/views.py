from django.http import JsonResponse
from datetime import datetime, date

def calculate_age(birth_date):
    today = date.today()
    age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    return age

def profile_view(request):
    profile = {
        "first_name": "ТвоєІм'я",          # заміни на своє ім'я (до 30 символів)
        "last_name": "ТвоєПрізвище",        # заміни на своє прізвище (до 30 символів)
        "birth_date": "2000-01-01",          # заміни на свою дату народження у форматі YYYY-MM-DD
        "email": "example@mail.com"          # заміни на свою пошту (до 100 символів)
    }
    
    birth_date_obj = datetime.strptime(profile["birth_date"], "%Y-%m-%d").date()
    profile["age"] = calculate_age(birth_date_obj)
    
    return JsonResponse(profile)

