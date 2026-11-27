{
    'website': 'https://vertel.se/apps/odoo-roll-out/rollout_gamification',
    "name": "Rollout Gamification Bridge",
    "version": "18.0.1.1.0",
    "category": "Project",
    "summary": "Bridge between rollout.role and gamification.badge with karma scoring",
    "depends": ["rollout", "gamification"],
    "data": [
        "security/ir.model.access.csv",
        "data/rollout_badges.xml",
        "views/rollout_gamification_views.xml",
    ],
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
