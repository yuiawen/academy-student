from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import date

class AcademyStudent(models.Model):
    _name = "academy.student"
    _description = "Academy Student"
    _order = "name"

    name = fields.Char(required=True)
    student_id = fields.Char(string="Student ID", required=True, index=True)
    gender = fields.Selection([("male", "Male"), ("female", "Female")], required=True)
    date_of_birth = fields.Date(string="Date of Birth")

    _sql_constraints = [
        ("student_id_unique", "unique(student_id)", "Student ID must be unique"),
    ]

    @api.constrains("date_of_birth")
    def _check_dob(self):
        today = date.today()
        for rec in self:
            if rec.date_of_birth and rec.date_of_birth > today:
                raise ValidationError("Date of Birth cannot be in the future")

    def action_delete(self):
        for rec in self:
            rec.unlink()
