from odoo import models ,fields

class Owner(models.Model):
     _name="owner"
     _description = 'Property Owner'

     name=fields.Char(required=True)
     phone=fields.Char()
     address=fields.Char()
                                                           # owner_id is a forgen key that connect between property and owner record
     property_ids=fields.One2many('property','owner_id')
     # one -> owner & many -> property