from django.db import models

# Create your models here.
class Cliente(models.Model):
    nome = models.CharField(max_index=100)
    email = models.EmailField(unique=True)
    criado_em = models.DateTimeField(auto_now_add=True)