# -*- coding: utf-8 -*-
{
    'name': "Custom Sale - Pickup Point",
    'summary': "Manage pickup points, products limits and pickup API ",
    'description': """
Long description of module's purpose
    """,
    'category': 'Sales',
    'version': '0.1',
    'depends': ['sale_management', 'account','hr'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
    ],
    "installable":True,
    "application": False,
}

