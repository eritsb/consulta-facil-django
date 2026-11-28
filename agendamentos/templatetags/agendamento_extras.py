from django import template
from datetime import date

register = template.Library()

MESES = [
    'janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho',
    'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro',
]

DIAS_SEMANA = [
    'domingo', 'segunda-feira', 'terça-feira', 'quarta-feira',
    'quinta-feira', 'sexta-feira', 'sábado',
]

STATUS_TEXTO = {
    'Agendado': 'Agendado',
    'Confirmado': 'Confirmado',
    'Realizado': 'Realizado',
    'Cancelado': 'Cancelado',
}

STATUS_TOM = {
    'Agendado': 'info',
    'Confirmado': 'sucesso',
    'Realizado': 'neutro',
    'Cancelado': 'erro',
}


@register.filter
def nome_dia(iso_date):
    if isinstance(iso_date, date):
        d = iso_date
    else:
        try:
            ano, mes, dia = str(iso_date)[:10].split('-')
            d = date(int(ano), int(mes), int(dia))
        except Exception:
            return ''
    return DIAS_SEMANA[d.weekday()]


@register.filter
def data_longa(iso_date, com_ano=True):
    if isinstance(iso_date, date):
        d = iso_date
    else:
        try:
            ano, mes, dia = str(iso_date)[:10].split('-')
            d = date(int(ano), int(mes), int(dia))
        except Exception:
            return 'Data não informada'
    base = f"{d.day} de {MESES[d.month - 1]}"
    return f"{base} de {d.year}" if com_ano else base


@register.filter
def hora_curta(hora):
    if hora is None:
        return '--:--'
    h = str(hora)
    return h[:5]


@register.filter
def status_texto(status):
    return STATUS_TEXTO.get(status, status)


@register.filter
def status_tom(status):
    return STATUS_TOM.get(status, 'neutro')


@register.filter
def esta_ativo(status):
    return status in ('Agendado', 'Confirmado')


@register.filter
def somar(valor, acrescimo):
    try:
        return int(valor) + int(acrescimo)
    except Exception:
        return valor


@register.filter
def get_item(dicionario, chave):
    if isinstance(dicionario, dict):
        return dicionario.get(chave, chave)
    return chave
