from odoo import models, fields


class MemberTag(models.Model):
    _name = 'member.tag'
    _description = 'Member Tag'
    _order = 'sequence,id'

    name = fields.Char(string='Name', required=True)
    sequence = fields.Integer(string='Sequence', default=10)