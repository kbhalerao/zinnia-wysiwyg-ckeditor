"""EntryAdmin for zinnia-ckeditor"""
from django import forms
from django.contrib import admin
from django.conf import settings
from django.utils.translation import gettext_lazy as _

from zinnia.models import Entry
from zinnia.admin.entry import EntryAdmin
from zinnia.admin.forms import EntryAdminForm
from zinnia.settings import ENTRY_BASE_MODEL

# CKEditor 5 support
from django_ckeditor_5.widgets import CKEditor5Widget

CONFIG_NAME = 'zinnia-content'
CKEDITOR_5_CONFIG = getattr(settings, 'CKEDITOR_5_CONFIGS', {})
if CONFIG_NAME not in CKEDITOR_5_CONFIG:
    CONFIG_NAME = 'default'


class EntryAdminCKEditorForm(EntryAdminForm):
    """
    Define the CKEditor 5 widget for the content field.
    """
    content = forms.CharField(
        label=_('Content'), required=False,
        widget=CKEditor5Widget(config_name=CONFIG_NAME))


class EntryAdminCKEditorMixin(object):
    """
    Mixin adding CKEditor for editing Entry.content field.
    """
    form = EntryAdminCKEditorForm


class EntryAdminCKEditor(EntryAdminCKEditorMixin,
                         EntryAdmin):
    """
    Enrich the default EntryAdmin with CKEditor.
    """
    pass


if ENTRY_BASE_MODEL == 'zinnia.models_bases.entry.AbstractEntry':
    admin.site.unregister(Entry)
    admin.site.register(Entry, EntryAdminCKEditor)
