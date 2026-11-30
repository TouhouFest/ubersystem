from os.path import dirname, join

from uber.jinja import template_overrides
from uber.utils import mount_site_sections, static_overrides

plugin_dir = dirname(__file__)
static_overrides(join(plugin_dir, 'static'))
template_overrides(join(plugin_dir, 'templates'))
mount_site_sections(plugin_dir)
