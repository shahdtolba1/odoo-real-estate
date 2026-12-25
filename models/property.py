# from zipfile import sizeCentralDir

from odoo import models ,fields , api
from odoo.exceptions import ValidationError

class Property(models.Model):
    _name = 'property'
    _description = 'Property'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    ref = fields.Char(default='new',readonly=True)
    name = fields.Char(required=True )
    description = fields.Text()
    data_available = fields.Date( tracking=1)
    postcode = fields.Char( size=4)
    expected_price = fields.Float(digits=(0,2))
    selling_price = fields.Float()
    expected_selling_date = fields.Date()
    is_late = fields.Boolean(compute='_compute_is_late', store=True)
    diff=fields.Float(compute='_compute_diff')
    bedrooms=fields.Integer()
    living_rooms=fields.Integer()
    garage=fields.Boolean()
    garden=fields.Boolean()
    garden_area=fields.Integer()
    garden_orientation=fields.Selection([
        ('north','North'),
        ('south','South'),
        ('east','East'),
        ('west','West')
    ],)
    active =fields.Boolean(string='Active' ,default=True)

    # many2one is a forgen key
    owner_id=fields.Many2one('owner')
    # many2many
    tag_ids=fields.Many2many('tag')
    #related field
    owner_address=fields.Char( related='owner_id.address',readonly=0)
    owner_phone=fields.Char(related='owner_id.phone')

    line_ids = fields.One2many('property.line', 'property_id')

    state=fields.Selection([
        ('draft','Draft'),
        ('pending','Pending'),
        ('sold','Sold'),
        ('closed','Closed')
    ],default='draft')

    _sql_constraints = [
        ('unique_name','unique("name")','this name is exist')
    ]

    @api.depends('expected_price','selling_price') #relational fields and tree fields and save rec as real record can use CRUD operation
    def _compute_diff(self):
        for rec in self:
            print("_compute_diff method")
            rec.diff= rec.expected_price-rec.selling_price

    @api.onchange('expected_price') #just read any change in tree method  AND save a change as a sudo record no real record doesnot use CRUD operation but use UPDATE method
    def _onchange_price(self):
        for rec in self:
            print("_onchange_price method")
            return {
                'warning':{'title':'warning' ,
                           'message':'negative value' ,
                           'type':'notification'
                           }
            }
        return None

    def action_draft(self):
        for rec in self:
            print("Drafting")
            rec.state='draft'


    def action_pending(self):
        for rec in self:
            print("Pending")
            rec.state='pending'


    def action_sold(self):
        for rec in self:
            print("sold")
            rec.state = 'sold'

    def action_closed(self):
        for rec in self:
            rec.state = 'closed'


#self in cron بتشاور على البروبيرتي وليس القيم اللي جوا يعني سيلف اصلا فاضية
    def check_expected_selling_date(self):
        property_ids=self.search([])
        for rec in property_ids:
            if rec.expected_selling_date and rec.expected_selling_date < fields.date.today():
                rec.is_late= True

    @api.depends('expected_selling_date', 'state')
    def _compute_is_late(self):
        today = fields.Date.today()
        for rec in self:
            rec.is_late = bool(
                rec.state not in ('sold', 'closed')
                and rec.expected_selling_date
                and rec.expected_selling_date < today
            )
    # integer validation by logic
    # @api.constrains('bedrooms')
    # def _check_bedrooms(self):
    #     for rec in self:
    #         if rec.bedrooms == 0:
    #             raise ValidationError('Please add valid number of bedrooms')
    #


    # crud operation {ORM - object relational mapping - methods}
    # 1- create method with create function
#     @api.model_create_multi
#     def create(self, vals):
#         res= super(Property,self).create(vals)
#         print('inside create method')
#         return res
#
# #     2- read with search function
#     @api.model
#     def _search(self, domain, offset=0, limit=None, order=None, access_rights_uid=None):
#         res= super(Property, self)._search(domain, offset, limit, order, access_rights_uid)
#         print('inside search(read) method')
#         return res
#
#     # 3-update method with write function
#     def write(self, vals):
#         res = super(Property,self).write(vals)
#         print('inside write(update) method')
#         return res
#     # 4- delete method with unlink function
#     def unlink(self):
#         res= super(Property,self).unlink()
#         print('inside unlink(delete) method')
#         return res


    def action(self):
        print(self.env['owner'].search([]))

    @api.model
    def create(self,vals):
        res=super(Property,self).create(vals)
        if res.ref=='new':
            res.ref=self.env['ir.sequence'].next_by_code('property_seq')
        return res


class PropertyLine(models.Model):
    _name = 'property.line'
    _description = 'Property Line'

    property_id = fields.Many2one('property')
    area = fields.Float()
    description = fields.Char()
