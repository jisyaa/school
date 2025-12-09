from odoo import api, fields, models

class SchoolClassroom(models.Model):
    _name = "school.classroom"
    _description = "Classroom"

    classroom_id = fields.Char(string="Classroom ID", default='New', tracking=True)
    name = fields.Char(required=True, help="Misal: 5A, 6B")
    homeroom_teacher = fields.Char(string="Wali Kelas")

    student_ids = fields.Many2many("school.student", string="Siswa")
    academic_year = fields.Char(required=True, help="Misal: 2025/2026")
    term = fields.Selection([
        ("ganjil", "Ganjil"),
        ("genap", "Genap"),
    ], required=True, default="ganjil")

    subject_ids = fields.Many2many("school.subject", string="Mata Pelajaran")

    display_name = fields.Char(compute="_compute_display_name", store=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('classroom_id') or vals['classroom_id'] == 'New':
                vals['classroom_id'] = self.env['ir.sequence'].next_by_code('school.classroom')
        return super().create(vals_list)

    def _compute_display_name(self):
        for rec in self:
            term = dict(self._fields['term'].selection).get(rec.term)
            rec.display_name = f"{rec.name} - {rec.academic_year} ({term})"