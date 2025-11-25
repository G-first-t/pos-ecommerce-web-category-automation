{
    'name': 'POS to Website Category Sync',
    'summary': 'Automatically sync POS product categories to Website/eCommerce categories',
    'description': 'Syncs POS categories to Website categories and updates menus.',
    'author': 'SoftNet',
    'website': 'https://softnet.com',
    'category': 'Website',
    'depends': ['product', 'website_sale', 'point_of_sale'],
    'data': [
        'data/cron.xml',
    ],
    'installable': True,
    'application': False,
}
