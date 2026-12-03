from django.db import models


class Veiculo(models.Model):
    TIPO_CHOICES = [
        ("carro", "Carro"),
        ("moto", "Moto"),
        ("caminhonete", "Caminhonete"),
    ]

    placa = models.CharField(max_length=8)
    modelo = models.CharField(max_length=50)
    cor = models.CharField(max_length=30)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    hora_entrada = models.DateTimeField(auto_now_add=True)
    # Ficam vazios enquanto o veículo está no pátio; são preenchidos na ação de saída
    hora_saida = models.DateTimeField(null=True, blank=True)
    valor_pago = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)

    class Meta:
        ordering = ["-hora_entrada"]

    def __str__(self):
        return f"{self.placa} - {self.modelo}"
