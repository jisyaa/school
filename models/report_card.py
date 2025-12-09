from odoo import models, fields, api

class SchoolReportCard(models.Model):
    _name = 'school.report.card'
    _description = 'Rapor Siswa'

    student_id = fields.Many2one('school.student', string="Siswa", required=True)
    classroom_id = fields.Many2one('school.classroom', string="Kelas", required=True)
    line_ids = fields.One2many('school.report.card.line', 'report_card_id', string="Detail Nilai")
    overall_average = fields.Float(string="Rata-rata Akhir", compute="_compute_overall_average", store=True)

    @api.depends('line_ids.final_score')
    def _compute_overall_average(self):
        for rec in self:
            scores = rec.line_ids.mapped('final_score')
            rec.overall_average = sum(scores)/len(scores) if scores else 0

    # ketika pilih kelas → auto isi mapel dari kelas itu
    @api.onchange('classroom_id')
    def _onchange_classroom_id(self):
        if self.classroom_id:
            subjects = self.classroom_id.subject_ids
            lines = []
            for subj in subjects:
                lines.append((0, 0, {
                    'subject_id': subj.id,
                }))
            self.line_ids = lines

    def action_print_report_card(self):
        """Cetak rapor murid"""
        return self.env.ref("school.action_print_report_card").report_action(self)

class SchoolReportCardLine(models.Model):
    _name = 'school.report.card.line'
    _description = 'Detail Nilai Rapor'

    report_card_id = fields.Many2one('school.report.card', string="Rapor", ondelete="cascade")
    subject_id = fields.Many2one('school.subject', string="Mata Pelajaran", required=True)

    test_score = fields.Float(string="Ulangan (5%)")
    assignment_score = fields.Float(string="Tugas (50%)")
    midterm_score = fields.Float(string="UTS (20%)")
    final_score_exam = fields.Float(string="UAS (20%)")

    final_score = fields.Float(string="Nilai Akhir", compute="_compute_final_score", store=True)

    @api.depends('test_score', 'assignment_score', 'midterm_score', 'final_score_exam')
    def _compute_final_score(self):
        for rec in self:
            rec.final_score = (
                (rec.test_score * 0.05) +
                (rec.assignment_score * 0.50) +
                (rec.midterm_score * 0.20) +
                (rec.final_score_exam * 0.20)
            )
