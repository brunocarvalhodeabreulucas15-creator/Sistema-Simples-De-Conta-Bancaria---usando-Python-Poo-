import hashlib
from rich import print as pr 

class Credencial:
    def __init__(self):
        self.__hash = None

    @property	
    def senha(self):
        return self.__hash
	
    @senha.setter
    def senha(self, chave):
        if len(chave) > 8:
            self.__hash = hashlib.sha256(chave.encode('utf-8')).hexdigest()
        else:
            raise Exception('Senha Invalida...Tente uma mais forte')
			
    def validar(self, chave):
        if self.__hash:
            usuario = hashlib.sha256(chave.encode('utf-8')).hexdigest()
            if usuario == self.__hash:
                pr("[bold green] Acesso permitido")
                return True
            else:
                raise Exception('senha incorreta...')
        else:
            pr("[bold yellow] Vc n tem cadastro ainda... por favor faça seu cadastro")
            return False