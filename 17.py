cumpleanios = [
    ("Ana", "15/03/1990"),
    ("Luis", "22/07/1985"),
    ("María", "03/03/1992"),
    ("Carlos", "10/12/1988"),
    ("Sofía", "29/07/1995"),
    ("Pedro", "01/01/1990"),
    ("Lucía", "17/12/1993"),
    ("Miguel", "20/01/1991"),
    ("Laura", "08/04/1987")
]

nombre_meses = {
    "01": "Enero", "02": "Febrero", "03": "Marzo", "04": "Abril",
    "05": "Mayo", "06": "Junio", "07": "Julio", "08": "Agosto",
    "09": "Septiembre", "10": "Octubre", "11": "Noviembre", "12": "Diciembre"
}

meses = {
    "01": [], "02": [], "03": [], "04": [],
    "05": [], "06": [], "07": [], "08": [],
    "09": [], "10": [], "11": [], "12": []
}

for nombre, fecha in cumpleanios:
    partes = fecha.split("/")        
    mes = partes[1]                  
    meses[mes].append(nombre)

for mes in sorted(meses):
    if meses[mes]:  
        print(f"{nombre_meses[mes]}: {', '.join(meses[mes])}")
