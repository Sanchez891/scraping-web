class Empresa:
    def __init__(self, nombre_empresa, rubro, nombre, apellido, gmail, numero_telefonico, web, ciudad):
        self.empresa = nombre_empresa
        self.rubro = rubro
        self.nombre = nombre
        self.apellido = apellido
        self.gmail = gmail
        self.numero_telefonico = numero_telefonico
        self.sitio_web = web
        self.ciudad = ciudad

    def __repr__(self):
        return f"Empresa('{self.empresa}', '{self.rubro}', '{self.ciudad}')"

    def es_valida(self):
        return bool(self.empresa) and "@" in self.gmail
