def atualizar_hist(hist,paciente):
    if paciente in hist:
        hist.remove(paciente)
    hist.append(paciente)
    return hist
        
def main():
    hist = ['Ana', 'Carlos', 'João', 'Bianca']
    novo = 'Carlos'
    print(f'hist atual: {hist}')
    hist = atualizar_hist(hist, novo)
    print(f'Hist atualizado: {hist}')
    
main()