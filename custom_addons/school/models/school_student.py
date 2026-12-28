from odoo import fields, models


class SchoolStudent(models.Model):
    _name = 'school.student'
    _description = 'Student'

    name = fields.Char(required=True, string = "student name")
    age = fields.Integer(string = "student age " , required = True)
    active = fields.Boolean(default=True)