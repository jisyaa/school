from odoo import api, fields, models

class SchoolStudent(models.Model):
    _name = "school.student"
    _description = "Student"
    _rec_name = "name"

    student_id = fields.Char(string="Student ID", default='New', tracking=True)
    name = fields.Char(required=True)
    student_code = fields.Char(string="NIS", required=True, index=True, copy=False)
    birth_date = fields.Date()
    gender = fields.Selection([
        ("male", "Laki-laki"), ("female", "Perempuan")
    ], default="male")
    guardian_name = fields.Char(string="Wali")
    guardian_phone = fields.Char(string="HP Wali")
    address = fields.Text()

    classroom_ids = fields.Many2many("school.classroom", string="Kelas")
    report_ids = fields.One2many("school.report.card", "student_id", string="Rapor")

    _sql_constraints = [
        ("student_code_uniq", "unique(student_code)", "NIS harus unik!"),
    ]

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('student_id') or vals['student_id'] == 'New':
                vals['student_id'] = self.env['ir.sequence'].next_by_code('school.student')
        return super().create(vals_list)