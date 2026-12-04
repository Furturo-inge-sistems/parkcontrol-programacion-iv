import os

from interfaz import Aplicacion

if os.path.exists("parqueadero.py"):
    from parqueadero import Parqueadero
else:
    # Temporal: mientras el Integrante 2 entrega parqueadero.py
    print("Aviso: no se encontro parqueadero.py, se usa parqueadero_demo.py")
    from parqueadero_demo import Parqueadero
#end if

def main():
    parqueadero = Parqueadero()
    parqueadero.cargar()
    app = Aplicacion(parqueadero)
    app.mainloop()
#end def

main()
