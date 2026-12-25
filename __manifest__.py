{
'name': 'App One',
'version': '17.0.0.1.0',
'author': 'shahd tolba',
'license': 'LGPL-3',
'category': 'Uncategorized',
    'depends': [
        'base','account','sale_management','mail','contacts'
    ],
'data': [
    'security/ir.model.access.csv',
    'data/sequences.xml',
    'views/base_menu.xml',
    'views/property_view.xml',
    'views/owner_view.xml',
    'views/tag_view.xml',
    'views/order_sale_view.xml',
    'views/res_partner_view.xml',
    'views/building_view.xml',
    'reports\property_report.xml',

],
'assets':{
        'web.assets_backend':['app_one\static\src\css\property.css']
    }
,
'application': True,
}