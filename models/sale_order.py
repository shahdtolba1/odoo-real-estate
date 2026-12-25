from odoo import models ,fields
#python inherit ->
class SaleOrder(models.Model):
     _inherit="sale.order"


     property_id=fields.Many2one('property') # model inherit -> inherit field , in db column increased one

     def action_confirm(self):
          res = super(SaleOrder,self).action_confirm()
          print("in action_confirm era")
          return res
     def action_cancel(self):
          res=super(SaleOrder,self).action_cancel
          print("in action_cancel")
          return res