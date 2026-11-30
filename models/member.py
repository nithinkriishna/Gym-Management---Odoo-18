from odoo import models, fields


class GymMember(models.Model):
    _name = 'gym.member'
    _description = 'Gym Member'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Name', required=True)
    date_of_birth = fields.Date(string='Date of Birth')
    gender = fields.Selection(
        [
            ('male', 'Male'),
            ('female', 'Female')
        ],
        string='Gender'
    )
    height = fields.Float(string='Height (cm)')
    weight = fields.Float(string='Weight (kg)')
    medical_issues = fields.Boolean(string='Medical Issues?')
    tag_ids=fields.Many2many(
        'member.tag',
        'member_tag_rel',
        'member_id',
        'tag_id',
        string="Tags"
    )