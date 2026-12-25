# from zipfile import sizeCentralDir

from odoo import models ,fields

class Building(models.Model):
    _name = 'building'
    _description = 'Buildings records'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'code'

    no=fields.Integer(string='Number')
    code=fields.Char(string='Code')
    description=fields.Text(string='Description')
    active =fields.Boolean(string='Active' ,default=True)


