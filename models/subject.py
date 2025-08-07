from odoo import models, fields

class SchoolSubject(models.Model):
    _name = 'school.subject'
    _description = 'Asignatura Académica'

    name = fields.Char(string='Nombre de la Asignatura', required=True)
    course_id = fields.Many2one('school.course', string='Curso', required=True)
    teacher_id = fields.Many2one('school.teacher', string='Docente', required=True)

    active = fields.Boolean(string='Activo', default=True)  # ✅ Campo agregado
