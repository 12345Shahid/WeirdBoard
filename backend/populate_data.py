import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'kaaj_backend.settings')
django.setup()

from kaaj_app.models import Takhti, Kaaj

# Ye populate karne ka script hai
def populate_karo():
    # Board banate hai
    t1, _ = Takhti.objects.get_or_create(naam="Main Board (Pradhan Takhti)")
    t2, _ = Takhti.objects.get_or_create(naam="Confidential Stuff (Goponiyo Kaaj)")

    # Kaaj banate hai
    Kaaj.objects.get_or_create(takhti=t1, shuru="Learn more weird things", awastha="baaki")
    Kaaj.objects.get_or_create(takhti=t1, shuru="Complete the task board", awastha="cholche")
    Kaaj.objects.get_or_create(takhti=t2, shuru="Drink tea", awastha="xatam")

    print("Data bhara gaya! ✅")

if __name__ == "__main__":
    populate_karo()
