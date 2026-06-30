import logging

logger = logging.getLogger(__name__)

# Common domain typos mapped to their correct versions.
# Add new entries as you encounter them in production.
DOMAIN_CORRECTIONS = {
    # Gmail
    'gmail.con': 'gmail.com',
    'gamil.com': 'gmail.com',
    'gmal.com': 'gmail.com',
    'gmial.com': 'gmail.com',
    'gmaill.com': 'gmail.com',
    'gmali.com': 'gmail.com',
    'gnail.com': 'gmail.com',
    'gmsil.com': 'gmail.com',
    'gmil.com': 'gmail.com',
    'gmai.com': 'gmail.com',
    'gmailcom': 'gmail.com',
    'gmaik.com': 'gmail.com',
    'gmaio.com': 'gmail.com',
    'gmeil.com': 'gmail.com',
    'gemail.com': 'gmail.com',
    'gimail.com': 'gmail.com',
    'gmail.om': 'gmail.com',
    'gmail.cm': 'gmail.com',
    'gmail.vom': 'gmail.com',
    'gmail.xom': 'gmail.com',
    # iCloud
    'icloud.con': 'icloud.com',
    'icoud.com': 'icloud.com',
    'iclould.com': 'icloud.com',
    'iclous.com': 'icloud.com',
    'icload.com': 'icloud.com',
    'icloud.vom': 'icloud.com',
    'icloud.cm': 'icloud.com',
    'icloud.om': 'icloud.com',
    # Yahoo
    'yahoo.con': 'yahoo.com',
    'yaho.com': 'yahoo.com',
    'yahooo.com': 'yahoo.com',
    'yaoo.com': 'yahoo.com',
    'yhoo.com': 'yahoo.com',
    'yahoo.vom': 'yahoo.com',
    'yahoo.cm': 'yahoo.com',
    'yahoo.om': 'yahoo.com',
    # Outlook
    'outlook.con': 'outlook.com',
    'outlok.com': 'outlook.com',
    'outloo.com': 'outlook.com',
    'outlook.vom': 'outlook.com',
    'outloook.com': 'outlook.com',
    # Hotmail
    'hotmail.con': 'hotmail.com',
    'hotmail.co': 'hotmail.com',
    'hotmial.com': 'hotmail.com',
    'hotmal.com': 'hotmail.com',
    'hotamil.com': 'hotmail.com',
    'hotmail.vom': 'hotmail.com',
    # AOL
    'aol.con': 'aol.com',
    'aol.vom': 'aol.com',
    'aol.cm': 'aol.com',
    # Live
    'live.con': 'live.com',
    'live.vom': 'live.com',
    # Protonmail
    'protonmail.con': 'protonmail.com',
    'protonmal.com': 'protonmail.com',
    'protonmail.vom': 'protonmail.com',
    # me.com
    'me.con': 'me.com',
    # msn.com
    'msn.con': 'msn.com',
    'msn.vom': 'msn.com',
    # mac.com
    'mac.con': 'mac.com',
}


def fix_email_domain(email):
    """
    Fix common email domain typos.

    Returns the corrected email string. If no correction is needed,
    returns the original email unchanged.

    Logs a warning when a correction is made so you can monitor
    how often typos are caught.
    """
    if '@' not in email:
        return email

    local, domain = email.rsplit('@', 1)
    domain_lower = domain.lower()
    corrected = DOMAIN_CORRECTIONS.get(domain_lower)

    if corrected is not None and corrected != domain_lower:
        fixed = f"{local}@{corrected}"
        logger.warning(
            "Auto-corrected email domain: '%s' -> '%s'",
            email,
            fixed,
        )
        return fixed

    return email
