# models/task.py
from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import date


class SchoolTask(models.Model):
    _name = 'school.task'
    _description = 'Tarea Académica'
    _order = 'due_date desc'

    name = fields.Char(string='Título de la Tarea', required=True)
    description = fields.Text(string='Descripción')
    subject_id = fields.Many2one('school.subject', string='Asignatura', required=True)
    course_id = fields.Many2one('school.course', string='Curso', related='subject_id.course_id', store=True)
    teacher_id = fields.Many2one('school.teacher', string='Docente', required=True)
    due_date = fields.Date(string='Fecha de Entrega', required=True)
    pdf_file = fields.Binary(string='Archivo PDF')
    pdf_filename = fields.Char(string='Nombre del Archivo')
    submission_ids = fields.One2many('school.task.submission', 'task_id', string='Entregas')

    @api.constrains('due_date')
    def _check_due_date(self):
        for record in self:
            if record.due_date and record.due_date < date.today():
                raise ValidationError("La fecha de entrega no puede ser anterior a hoy.")


class TaskSubmission(models.Model):
    _name = 'school.task.submission'
    _description = 'Entrega de Tarea'
    _order = 'submission_date desc'

    task_id = fields.Many2one('school.task', string='Tarea', required=True)
    student_id = fields.Many2one('school.student', string='Estudiante', required=True)
    submission_date = fields.Date(string='Fecha de Envío', default=fields.Date.context_today)
    file = fields.Binary(string='Archivo')
    file_name = fields.Char(string='Nombre del Archivo')
    feedback = fields.Text(string='Observación del Docente')
    score = fields.Float(string='Calificación')
    graded = fields.Boolean(string='Calificada', default=False)
