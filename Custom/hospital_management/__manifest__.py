{
    'name': 'Hospital Management',
    'version': '1.0',
    'summary': 'Hospital Management System',
    'description': 'A custom module to manage patient records.',
    'category': 'Medical Depratement',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/patient_actions.xml',
        'views/patient_views.xml',
        'views/patient_menus.xml',
    ],
    'installable': True,
    'application': True,
}


