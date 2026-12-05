from wtforms import (BooleanField, EmailField, HiddenField, SelectField,
                     SelectMultipleField, StringField, TextAreaField)
from wtforms.validators import Optional

from uber.config import c
from uber.forms import (CustomValidation, MagForm, MultiCheckbox,
                        NumberInputGroup, Ranking, SelectBooleanField)
from uber.l10n import FluentLazy, FormatLazy, MarkupLazy
from uber.models import MagModel

__all__ = [
    'AdminArtistMarketplaceFields', 'AdminArtistMarketplaceForm',
    'AdminDoujinTablesForm', 'ArtistMarketplaceForm', 'DoujinTablesForm'
]


class ArtistMarketplaceForm(MagForm):
    name = StringField(
        'Business Name',
        description=FluentLazy('artist-marketplace-name-description')
    )
    display_name = StringField(
        description=FluentLazy('artist-marketplace-display-name-description')
    )
    email_address = EmailField('Email Address', render_kw={'placeholder': 'test@example.com'})
    website = StringField()
    tax_number = StringField(
        c.ARTIST_MARKETPLACE_TAX_LABEL,
        None if c.ARTIST_MARKETPLACE_TAX_REQUIRED else [Optional()],
        description=FormatLazy('{} {}', FluentLazy(
            'artist-marketplace-tax-number-description',
            {'tax-label': c.ARTIST_MARKETPLACE_TAX_LABEL}
        ), (
            '' if c.ARTIST_MARKETPLACE_TAX_REQUIRED
            else FluentLazy(
                'artist-marketplace-tax-number-description-optional'
            )
        )),
        render_kw={
            'pattern': c.ARTIST_MARKETPLACE_TAX_PATTERN,
            'placeholder': c.ARTIST_MARKETPLACE_TAX_EXAMPLE
        }
    )
    # Doujin tables extension
    table_number = StringField(
        description=FluentLazy('artist-marketplace-late-field-description')
    )
    selling_nsfw = SelectBooleanField()
    categories = SelectMultipleField(
        coerce=int, choices=c.ARTIST_MARKETPLACE_CATEGORIES_OPTS,
        widget=MultiCheckbox()
    )
    categories_text = StringField()
    description = TextAreaField(
        description=FluentLazy('artist-marketplace-description-description')
    )

    seating_requests = TextAreaField('Seating Requests', description="Let us know where you would like to be sat in the marketplace, e.g., seated next to someone specific.")
    accessibility_requests = TextAreaField('Accessibility Requests', description="Let us know any accessibility needs, e.g., if you need space for a wheelchair.")

    # Doujin tables attestations
    has_english_attestation = BooleanField()
    no_ai_attestation = BooleanField()

    terms_accepted = BooleanField(MarkupLazy(FluentLazy(
        'artist-marketplace-terms-accepted-label', {
            'fee': c.ARTIST_MARKETPLACE_FEE,
            'rules': FormatLazy(
                '<a href="{}">{}</a>', c.ARTIST_MARKETPLACE_RULES_URL,
                FluentLazy('artist-marketplace-rules', {
                    'artist-marketplace-name': c.ARTIST_MARKETPLACE_NAME
                })
            )
        }
    )), default=False)

    copy_email = BooleanField(FluentLazy(
        'artist-marketplace-copy-email-label', {
            'artist-marketplace-name': c.ARTIST_MARKETPLACE_NAME
        }
    ), default=False)

    def get_non_admin_locked_fields(self, _: MagModel) -> set[str]:
        return {'table_number'}


class DoujinTablesForm(ArtistMarketplaceForm):
    '''
    Variant of the ArtistMarketplaceForm used when shifts are enabled
    (such as for doujin events).
    '''
    allocated_shift = SelectField(
        'Allocated Shift',
        [Optional()],
        description=FluentLazy('artist-marketplace-late-field-description'),
        coerce=int,
        choices=[(0, '')] + [
            (key, value['name'])
            for key, value in c.ARTIST_MARKETPLACE_SHIFTS_OPTS
        ]
    )
    shift_preference = SelectMultipleField(
        coerce=int, choices=c.ARTIST_MARKETPLACE_SHIFTS_OPTS,
        widget=Ranking(c.ARTIST_MARKETPLACE_SHIFTS_OPTS)
    )

    def get_non_admin_locked_fields(self, model: MagModel) -> set[str]:
        return super().get_non_admin_locked_fields(model) | {'allocated_shift'}


class AdminArtistMarketplaceFields(MagForm):
    field_validation = CustomValidation()

    attendee_id = HiddenField('Attendee ID')
    status = SelectField('Entry Status', coerce=int, choices=c.MARKETPLACE_STATUS_OPTS)
    overridden_price = StringField('Application Fee',
                                   widget=NumberInputGroup(), render_kw={'placeholder': c.ARTIST_MARKETPLACE_FEE})
    admin_notes = TextAreaField('Admin Notes')


class AdminArtistMarketplaceForm(
    ArtistMarketplaceForm, AdminArtistMarketplaceFields
):
    '''
    ArtistMarketplaceForm with additional fields only present in the admin
    panel.
    '''


class AdminDoujinTablesForm(DoujinTablesForm, AdminArtistMarketplaceFields):
    '''
    DoujinTablesForm with additional fields only present in the admin panel.
    '''
