from gssapi.raw.names import Name


def authorize_localname(name: Name, user: Name) -> None:
    """Authorize a GSSAPI name to act as a local name.

    This method checks whether a mechanism name is authorized to act as the
    given local name. It returns ``None`` if authorized, and raises a
    :class:`~gssapi.exceptions.GSSError` (such as
    :class:`~gssapi.exceptions.UnauthorizedError`) if not authorized or if an
    error occurs.

    Args:
        name (Name): the mechanism name to check
        user (Name): the local name to check against

    Raises:
        ~gssapi.exceptions.UnauthorizedError: the name is not authorized
        ~gssapi.exceptions.GSSError
    """
