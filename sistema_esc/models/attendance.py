from odoo import models, fields
from datetime import date


class SchoolAttendance(models.Model):
    _name = 'school.attendance'
    _description = 'Registro de Asistencia'
    _order = 'fecha desc, student_id'

    student_id = fields.Many2one('school.student', string='Estudiante', required=True)
    subject_id = fields.Many2one('school.subject', string='Asignatura', required=True)
    course_id = fields.Many2one('school.course', string='Curso', related='subject_id.course_id', store=True)
    fecha = fields.Date(string='Fecha', default=date.today, required=True)
    presente = fields.Boolean(string='Presente', default=False)

    _sql_constraints = [
        ('attendance_unique', 'unique(student_id, subject_id, fecha)',
         'Ya se ha registrado asistencia para este estudiante en esta asignatura hoy.')
    ]



