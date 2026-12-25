from odoo import models ,fields
#model inherit -> inherit all fields and add new table in db that name in client with field and attributes of owner table
class Clients(models.Model):
     _name="client"
     _inherit = "owner"
