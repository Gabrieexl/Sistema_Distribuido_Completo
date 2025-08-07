from odoo import models, fields

class SchoolCourse(models.Model):
    _name = 'school.course'
    _description = 'Curso Académico'

    name = fields.Char(string='Nombre del Curso', required=True)
    level = fields.Selection([
        ('primary', 'Primaria'),
        ('secondary', 'Secundaria'),
        ('pre_university', 'Preuniversitario')
    ], string='Nivel', required=True)
    section = fields.Char(string='Sección')
    subject_ids = fields.One2many('school.subject', 'course_id', string='Asignaturas')
    student_ids = fields.One2many('school.student', 'course_id', string='Estudiantes')

