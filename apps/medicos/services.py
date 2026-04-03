from datetime import datetime, timedelta

def gerar_slots(hora_inicio, hora_fim, intervalo_minutos):
    slots = []
    cursor = datetime.combine(datetime.today(), hora_inicio)
    limite = datetime.combine(datetime.today(), hora_fim)

    while cursor < limite:
        slots.append(cursor.time())
        cursor += timedelta(minutes=intervalo_minutos)

    return slots
