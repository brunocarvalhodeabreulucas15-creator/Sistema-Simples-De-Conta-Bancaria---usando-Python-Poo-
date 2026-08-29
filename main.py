from classe_30 import Credencial

def main():
	c = Credencial()
	
	# 1. Primeiro cria a senha
	c.senha = "minhasenha12345"
	
	# 2. Depois tenta validar com a mesma senha
	c.validar("minhasenha12345")
	
if __name__=="__main__":
	main()