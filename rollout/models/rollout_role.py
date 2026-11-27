"""Rollout Role — role-specific requirements for rollout projects."""

from odoo import models, fields


class RolloutRole(models.Model):
    _name = 'rollout.role'
    _description = 'Rollout Role'
    _order = 'name'

    project_id = fields.Many2one(
        'rollout.project', string='Project', required=True, ondelete='cascade')
    name = fields.Char('Role Name', required=True)
    description = fields.Text('Description')

    # Required skills for this role
    required_skill_ids = fields.One2many(
        'rollout.role.skill', 'role_id', string='Required Skills')

    # `required_course_ids` (slide.channel) och `required_badge_ids`
    # (gamification.badge) låg här men flyttades till bryggmodulerna
    # (2026-11-27): rollout är "fully standalone" och beror varken på
    # website_slides eller gamification. Ett Many2many mot en modell som inte
    # finns när registret byggs skriver `_unknown` i
    # ir_model_fields.relation, och den posten rättas aldrig av en senare
    # uppgradering (Odoo vägrar ändra basfält via ORM).
    #
    #   rollout_lms           (depends: rollout, website_slides)
    #   rollout_gamification  (depends: rollout, gamification)

    # Task templates for onboarding
    task_template_ids = fields.One2many(
        'rollout.role.task.template', 'role_id',
        string='Task Templates')

    # Assigned employees
    employee_ids = fields.Many2many(
        'hr.employee', 'rollout_role_employee_rel', 'role_id', 'employee_id',
        string='Assigned Employees')

    # Phase scoping
    phase_ids = fields.Many2many(
        'rollout.phase', 'rollout_role_phase_rel', 'role_id', 'phase_id',
        string='Active in Phases')


class RolloutRoleSkill(models.Model):
    _name = 'rollout.role.skill'
    _description = 'Role Skill Requirement'

    role_id = fields.Many2one('rollout.role', required=True, ondelete='cascade')
    skill_id = fields.Many2one('hr.skill', string='Skill', required=True)
    required_level = fields.Char('Required Level')


class RolloutRoleTaskTemplate(models.Model):
    _name = 'rollout.role.task.template'
    _description = 'Role Task Template'

    role_id = fields.Many2one('rollout.role', required=True, ondelete='cascade')
    name = fields.Char('Task Name', required=True)
    description = fields.Text('Description')
    sequence = fields.Integer('Sequence', default=10)
