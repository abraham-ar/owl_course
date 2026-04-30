{
    'name': 'Owl Course',
    'version': '19.0.1.0',
    'summary': 'Módulo de gestión prestamos',
    'author': 'Oohel Technologies S.A. de C.V.',
    'maintainer': 'Abraham Arteaga <abraham.oohel@gmail.com>',
    'contributors': [
        'Abraham Arteaga <abraham.oohel@gmail.com>',
    ],
    'category': 'Modulo de practica',
    'description':
        """
        Este es un modelo de practica para aprender a usar el framework Owl.
        """,
    'depends': [
        'base',
        'web',
        'sale_management',
    ],
    'data': [
        'views/menus.xml',
        'views/hello_world_actions.xml',
        'views/user_actions.xml',
        'views/counter_actions.xml',
        'views/reloj_actions.xml',
        'views/todo_actions.xml',
        'views/company_dashboard_actions.xml',
        'views/posts_actions.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'owl_course/static/src/**/*'
        ],
        'web.assets_frontend': [

        ],
    },
    'installable': True,
    'auto_install': False,
    'application': True,  # True solo cuando el modulo es un modulo completo
}
