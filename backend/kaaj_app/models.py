from django.db import models

# Oye, ye board ka table hai ボード
class Takhti(models.Model):
    naam = models.CharField(max_length=100) # naam mane name
    bunthe_thake = models.DateTimeField(auto_now_add=True) # creation time basically

    def __str__(self):
        return self.naam

# Kaaj mane task/work. Choto list.
class Kaaj(models.Model):
    takhti = models.ForeignKey(Takhti, related_name='kaaj_guloo', on_delete=models.CASCADE)
    shuru = models.CharField(max_length=200) # description
    awastha = models.CharField(max_length=20, default='baaki') # status: baaki (todo), cholche (progress), xatam (done)
    kab_tak = models.DateTimeField(auto_now=True) # last updated maybe?

    def __str__(self):
        return f"{self.shuru} - {self.awastha}"
