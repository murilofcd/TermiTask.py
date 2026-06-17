from datetime import datetime

formato_data_hora = '%d/%m/%Y %H:%M'

compromissos = []

proximo_id =1

def ler_data_hora():
  while True:
    try:
        data_hora_str = input('Digite a data e hoario do seu compromisso (DD/MM/AAAA HH:MM): ')
        data_hora = datetime.strptime(data_hora_str, formato_data_hora)
        return data_hora
    except ValueError:
            print('A data está no formato errado, digite novamente')

def ler_titulo_nao_vazio():
    while True:
       titulo = input('Digite o titulo do seu compromisso: ')
       if titulo == '':
           print('voce digitou um titulo vazio, digite novamente')
           continue
       else:
           return titulo


def adicionar_compromissos():
    global proximo_id
    titulo = ler_titulo_nao_vazio()
    data_hora = ler_data_hora()
    compromisso = {
    'id': proximo_id ,
    'titulo': titulo,
    'data_hora': data_hora,

    }
    compromissos.append(compromisso)
    proximo_id +=1

    print('Compromisso adicionado com sucesso!')

def formatar_compromissos(compromisso):
    data_hora = compromisso['data_hora']
    data_str = data_hora.strftime(formato_data_hora)
    return f"{compromisso['id']} | {data_str} | {compromisso['titulo']}"

def listar_compromissos(apenas_futuros=False):
    if not compromissos:
        print('Nenhum compromisso cadastrado')
        return

    agora = datetime.now()

    if apenas_futuros:
        compromissos_filtrados = [compromisso for compromisso in compromissos if compromisso['data_hora']>=agora]
    else:
        compromissos_filtrados = list(compromissos)
    if not compromissos_filtrados:
        print('Nenhum compromisso para exibir com esse filtro')
        return

    compromissos_filtrados.sort(key=lambda x: x['data_hora'])
    for compromisso in compromissos_filtrados:
        print(formatar_compromissos(compromisso))

def remove_compromisso():
    try:
        remove = int(input('Digite o id do compromisso que deseja remover: '))
    except ValueError:
        print('Id solicitado invalido')
        return
    for compromisso in compromissos:
        if compromisso['id'] == remove:
            compromissos.remove(compromisso)
            print(f'compromisso com id {remove} removido com sucesso')
        else:
            print(f'Nehum compromisso encontrado com id {remove}')
