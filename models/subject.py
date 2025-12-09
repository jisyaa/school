from odoo import api, fields, models

class SchoolSubject(models.Model):
    _name = "school.subject"
    _description = "Subject"
    _rec_name = "name"

    subject_id = fields.Char(string="Subject ID", default='New', tracking=True)
    name = fields.Char(required=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('subject_id') or vals['subject_id'] == 'New':
                vals['subject_id'] = self.env['ir.sequence'].next_by_code('school.subject')
        return super().create(vals_list)