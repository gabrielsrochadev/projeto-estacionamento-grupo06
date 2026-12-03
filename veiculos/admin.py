from django.contrib import admin

from .models import Veiculo


@admin.register(Veiculo)
class VeiculoAdmin(admin.ModelAdmin):
    list_display = ["id", "placa", "modelo", "cor", "tipo", "hora_entrada", "hora_saida", "valor_pago"]
    list_filter = ["tipo", "hora_entrada"]
    search_fields = ["placa", "modelo"]
