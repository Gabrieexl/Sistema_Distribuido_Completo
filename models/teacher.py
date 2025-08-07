from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class Teacher(models.Model):
    _name = 'school.teacher'
    _description = 'Docente'

    name = fields.Char(string="Nombre", required=True)
    dni = fields.Char(string="DNI", required=True)
    email = fields.Char(string="Correo electrónico", required=True)
    hire_date = fields.Date(string="Fecha de contratación")
    subject_ids = fields.One2many('school.subject', 'teacher_id', string="Asignaturas")
    user_id = fields.Many2one('res.users', string="Usuario vinculado", readonly=True)
    password = fields.Char(string="Contraseña", required=True)

    @api.model
    def create(self, vals):
        if 'email' not in vals or 'password' not in vals:
            raise ValidationError(_("Correo y contraseña son requeridos para crear el usuario del docente."))

        user = self.env['res.users'].sudo().create({
            'name': vals.get('name'),
            'login': vals.get('email'),
            'password': vals.get('password'),
            'groups_id': [(6, 0, [self.env.ref('base.group_portal').id])]
        })
        vals['user_id'] = user.id
        return super(Teacher, self).create(vals)

    def write(self, vals):
        for record in self:
            if record.user_id:
                if 'email' in vals:
                    record.user_id.login = vals['email']
                if 'name' in vals:
                    record.user_id.name = vals['name']
                if 'password' in vals:
                    record.user_id.sudo().write({'password': vals['password']})
        return super(Teacher, self).write(vals)
