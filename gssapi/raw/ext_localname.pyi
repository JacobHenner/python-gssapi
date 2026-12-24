import typing as t

from gssapi.raw.names import Name
from gssapi.raw.oids import OID


def localname(
    name: Name,
    mech: t.Optional[OID] = None,
) -> bytes:
    """Get the local name for a GSSAPI name.

    This method determines the local name associated with a GSSAPI
    name, optionally for a given mechanism.

    Args:
        name (Name): the GSSAPI name to map to a local name
        mech (~gssapi.OID): the mechanism to use for the mapping
            (or None for the default)

    Returns:
        bytes: the local name

    Raises:
        ~gssapi.exceptions.GSSError
    """
