from datetime import datetime



data_e_hora_atuais = datetime.now()
data_pura = data_e_hora_atuais.date()
data = data_pura.strftime("%d/%m/%Y")
hora_pura = data_e_hora_atuais.time().replace(microsecond=0)
print(f"{data} {hora_pura}")

dia_ano_novo = datetime(data_pura.year + 1, 1, 1).date()
dias_promocao = (dia_ano_novo - data_pura).days
print("*** Atenção ***")
print(f"Faltam {dias_promocao} dias para a promoção de Ano Novo.")