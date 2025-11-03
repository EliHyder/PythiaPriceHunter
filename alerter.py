# Arquivo: alerter.py
def send_alert(target_name: str, current_price: float, target_price: float) -> None:
    # Adicionando \n para que o alerta seja mais visualmente separado
    print(f"\n[ALERTA PYTHIA PRICE HUNTER] 🚨 Preço-Alvo Atingido!")
    print(f"O produto '{target_name}' está com preço de R${current_price:.2f}.")
    print(f"O Preço alvo era R${target_price:.2f}. Ação recomendada: COMPRAR!")
    print("----------------------------------------------------------\n")