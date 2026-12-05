from wtforms import validators
from wtforms.validators import ValidationError

from uber.config import c
from uber.forms.artist_marketplace import *
from uber.l10n import FluentLazy


ArtistMarketplaceForm.field_validation.required_fields = {
    'name': FluentLazy('artist-marketplace-name-validator'),
    'email_address': ("Please enter an email address.", 'copy_email', lambda x: not x.data),
    'selling_nsfw': FluentLazy('artist-marketplace-selling-nsfw-validator'),
    'categories': FluentLazy('artist-marketplace-categories-validator'),
    'categories_text': (
        FluentLazy('artist-marketplace-categories-text-validator'),
        'categories', lambda x: c.OTHER in (x or [])
    ),
    'description': FluentLazy('artist-marketplace-description-validator'),
    'has_english_attestation': FluentLazy(
        'artist-marketplace-has-english-attestation-validator'
    ),
    'no_ai_attestation': FluentLazy(
        'artist-marketplace-no-ai-attestation-validator'
    ),
    'terms_accepted': FluentLazy(
        'artist-marketplace-terms-accepted-validator', {
            'artist-marketplace-name': c.ARTIST_MARKETPLACE_NAME
        }
    )
}

if c.ARTIST_MARKETPLACE_TAX_REQUIRED:
    ArtistMarketplaceForm.field_validation.required_fields['tax_number'] = \
        FluentLazy('artist-marketplace-tax-number-validator', {
            'tax-label': c.ARTIST_MARKETPLACE_TAX_LABEL
        })

ArtistMarketplaceForm.field_validation.validations['email_address']['optional'] = validators.Optional()
ArtistMarketplaceForm.field_validation.validations['tax_number']['pattern_match'] = \
    validators.Regexp(
        c.ARTIST_MARKETPLACE_TAX_PATTERN,
        message=FluentLazy('artist-marketplace-tax-number-validator', {
            'tax-label': c.ARTIST_MARKETPLACE_TAX_LABEL
        })
    )


AdminArtistMarketplaceFields.field_validation.required_fields['attendee_id'] = \
    "You must select an attendee for this marketplace application."


@AdminArtistMarketplaceFields.field_validation('overridden_price')
def is_unset_or_number(form, field):
    if not field.data:
        return

    try:
        price = int(field.data)
    except ValueError:
        raise ValidationError("Application fee must be a number, or left blank.")
    if price < 0:
        raise ValidationError("Application fee must be a number that is 0 or higher, or left blank.")


DoujinTablesForm.field_validation.required_fields = {
    'shift_preference': FluentLazy(
        'artist-marketplace-shift-preference-validator'
    )
}
