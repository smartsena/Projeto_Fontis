from django.contrib import admin
from .models import Contribuicao

@admin.register(Contribuicao)
class ContribuicaoAdmin(admin.ModelAdmin):
    list_display = ('data', 'membro', 'congregacao', 'tipo', 'valor', 'forma_pagamento')
    list_filter = ('tipo', 'forma_pagamento', 'congregacao', 'data')
    search_fields = ('membro__nome', 'congregacao__nome', 'observacao')
    date_hierarchy = 'data'
