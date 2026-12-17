from time import sleep

print()
print("=" * 30)
print("CONTA BANCÁRIA".center(30))
print("=" * 30)

extrato = 850
limite_saques = 3
contagem_saques = 0


while True:
    print("\nESCOLHA UM SERVIÇO PARA REALIZAR")
    print('''[ 1 ] DEPÓSITO\n[ 2 ] SAQUE\n[ 3 ] EXTRATO\n[ 4 ] SAIR''')


#========================================= SERVIÇOS ==================================================================

    servico = int(input("\nQUAL SERVIÇO? "))

    if servico <= 0 or servico > 4:
        print("ERRO! ESCOLHA UM DOS 3 SERVIÇOS DISPONÍVEL.")
        continue

#========================================= DEPÓSITO ==================================================================

    if servico == 1:
        deposito = float(input("QUAL VALOR DE DEPÓSITO DESEJA FAZER? R$"))

        if deposito <= 0:
            print("ERRO DE DEPÓSITO! VALOR INFORMADO É INVÁLIDO")

        else:
            extrato = extrato + deposito
            print(f"VOCÊ DEPOSITOU R${deposito:.2f} EM SUA CONTA BANCÁRIA, SEU SALDO TOTAL É R${extrato:.2f}")



#============================================= SAQUE ==================================================================


    if servico == 2:
        saque = float(input("\nQUAL VALOR DESEJA SACAR? R$"))

        if saque > extrato:
            print("ERRO DE SAQUE! SEM SALDO DISPONÍVEL.")


        elif saque > 500:
            print("ERRO DE SAQUE! SEU LIMITE DIÁRIO É DE R$500 TENDO 3 SAQUES DIÁRIOS DISPONÍVEL.")


        elif contagem_saques >= limite_saques:
            print("ERRO DE SAQUE! VOCÊ JA ATINGIU SEUS 3 SAQUES DIÁRIOS")


        elif saque > 0:
            extrato = extrato - saque
            contagem_saques = contagem_saques + 1
            print(f"VOCÊ SACOU R${saque:.2f} DA SUA CONTA, SEU EXTRATO NO MOMENTO É DE R${extrato:.2f}")


        else:
            print("ERRO! O VALOR INFORMADO É INVÁLIDO")



#============================================= EXTRATO ================================================================


    if servico == 3:
        print("\n=========== EXTRATO ===========")
        print(f"R${extrato:.2f}".center(30))
        print("===============================")



# =============================================== SAIR ================================================================


    if servico == 4:
        print("SAINDO DO SISTEMA...")
        sleep(2)
        break









