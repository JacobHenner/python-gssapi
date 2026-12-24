from gssapi.raw.names import Name


def userok(name: Name, username: bytes) -> bool:
    """Determine whether a GSSAPI name is authorized to act as a local user.

    Like :func:`~gssapi.raw.ext_authorize_localname.authorize_localname`, this
    checks local access, but it accepts only system usernames and reports
    denial as ``False``.

    Args:
        name (Name): the GSSAPI name to check
        username (bytes): the local username to check against

    Returns:
        bool: whether or not the name is authorized to act as the user

    Raises:
        ValueError: if the local username contains a NUL byte
    """
