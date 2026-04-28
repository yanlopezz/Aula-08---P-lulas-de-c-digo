def especialistaTop(consultas):
    cont = {}
    for c in consultas:
        esp = c['especialidade']
        if esp not in cont:
            cont[esp] = 0
        cont[esp] += 1
    maior_esp = ''
    max_valor = -1
    for esp in cont:
        if cont[esp] > max_valor:
            maior_esp = esp
    return maior_esp

def main():
    consultar = [
        {'paciente': 'Bianca', 'especialidade': 'Cardiologia'},
        {'paciente': 'Lucas', 'especialidade': 'Ortopedia'},
        {'paciente': 'João', 'especialidade': 'Cardiologia'},
        {'paciente': 'Júlia', 'especialidade': 'Cardiologia'},
    ]
    print(especialistaTop(consultar))