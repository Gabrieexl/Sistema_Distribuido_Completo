from odoo import models, fields

class Announcement(models.Model):
    _name = 'school.announcement'
    _description = 'Comunicado Escolar'

    title = fields.Char(string="Título", required=True)
    body = fields.Text(string="Contenido", required=True)
    date = fields.Datetime(string="Fecha de publicación", default=fields.Datetime.now)
    target = fields.Selection([
        ('student', 'Solo Estudiantes'),
        ('teacher', 'Solo Docentes'),
        ('all', 'Todos')
    ], string="Destinatario", required=True, default='all')

    active = fields.Boolean(string='Activo', default=True)  # ✅ Campo agregado
