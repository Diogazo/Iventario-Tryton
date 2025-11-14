from trytond.pool import Pool
from . import inventory

def register():
    Pool.register(
        inventory.Location,
        inventory.Equipment,
        inventory.MaintenanceLog,
        module='university_inventory', type_='model')