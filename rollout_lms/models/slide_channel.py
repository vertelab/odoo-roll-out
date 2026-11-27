# -*- coding: utf-8 -*-
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models


class SlideChannel(models.Model):
    _inherit = 'slide.channel'

    rollout_role_id = fields.Many2one(
        'rollout.role', string='Rollout Role',
        help='Rollout role this course is required for',
    )


class RolloutRole(models.Model):
    """LMS-kopplingen på rollen.

    Fältet låg tidigare i `rollout`, som är "fully standalone" och inte beror
    på website_slides. Comodel `slide.channel` löstes då till `_unknown` när
    registret byggdes utan LMS-modulen, och `ir_model_fields.relation`
    rättades aldrig av en senare uppgradering (Odoo vägrar ändra basfält via
    ORM). Här finns beroendet.
    """

    _inherit = 'rollout.role'

    required_course_ids = fields.Many2many(
        'slide.channel', 'rollout_role_required_course_rel', 'role_id', 'course_id',
        string='Required Courses',
        help='LMS courses required for this role')
