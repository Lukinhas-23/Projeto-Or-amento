from Calculos_Orcamento import *

def menu():
    print ("""
    Bem-Vindo ao Sistema de Aluguel da R.M

    Qual imóvel gostária de alugar?
    1- Casa
    2- Apartamento
    3- Estudio

    """)
    
    escolha_imovel = (input("Escolha:" ))
    
    while escolha_imovel != "1" and escolha_imovel != "2" and escolha_imovel != "3":
        escolha_imovel = (input("""======xx======
Opção inválida! Escolha uma opção ."

Digite sua opção: """))
    
    if escolha_imovel == "1":
        casa().calcular()
        
        
    elif escolha_imovel == "2":
        apartamento().calcular()
        
        
    elif escolha_imovel == "3":
        estudio().calcular()
               
menu ()