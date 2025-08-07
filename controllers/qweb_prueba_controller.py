from odoo import http
from odoo.http import request

class QwebPruebaController(http.Controller):

    @http.route('/my/qweb_prueba', type='http', auth='user', website=True)
    def qweb_prueba(self, **kw):
        # Renderiza el template QWeb 'test_dashboard' dentro del módulo 'sistema_esc'
        return request.render('sistema_esc.test_dashboard')
