from trytond.model import ModelSQL, ModelView, fields
from trytond.pool import Pool
from trytond.pyson import Eval

class Location(ModelSQL, ModelView):
    'Ubicación del Equipo'
    __name__ = 'university.location'
    
    name = fields.Char('Nombre', required=True, help="Ej: Laboratorio 101, Almacén B")
    code = fields.Char('Código', help="Ej: LAB101")

    @classmethod
    def __setup__(cls):
        super().__setup__()
        cls._order.insert(0, ('name', 'ASC'))

class Equipment(ModelSQL, ModelView):
    'Equipo de Laboratorio'
    __name__ = 'university.equipment'
    
    name = fields.Char('Nombre del Equipo', required=True)
    serial_number = fields.Char('Número de Serie')
    status = fields.Selection([
        ('operative', 'Operativo'),
        ('maintenance', 'En Mantenimiento'),
        ('out_of_service', 'Fuera de Servicio'),
        ], 'Estado', required=True)
    
    location = fields.Many2One('university.location', 'Ubicación')
    
    logs = fields.One2Many('university.maintenance.log', 'equipment', 'Registros de Mantenimiento')
    
    @classmethod
    def __setup__(cls):
        super().__setup__()
        cls._order.insert(0, ('name', 'ASC'))

    @staticmethod
    def default_status():
        return 'operative'

    def get_rec_name(self, name):
        return '%s [%s]' % (self.name, self.serial_number or 'N/A')

class MaintenanceLog(ModelSQL, ModelView):
    'Registro de Mantenimiento'
    __name__ = 'university.maintenance.log'
    
    date = fields.Date('Fecha', required=True)
    description = fields.Text('Descripción', required=True)
    
    equipment = fields.Many2One('university.equipment', 'Equipo', required=True,
        states={'invisible': bool(Eval('equipment'))})
    
    @classmethod
    def __setup__(cls):
        super().__setup__()
        cls._order.insert(0, ('date', 'DESC'))

    @staticmethod
    def default_date():
        return Pool().get('ir.date').today()