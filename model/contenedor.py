class Contenedor:
    #costructor
    def __init__(self, codigo):
        self.codigo = codigo

    # metodo para poder mostrarlo en el main
    def __str__(self):
        
        return f"Contenedor {self.codigo} "
