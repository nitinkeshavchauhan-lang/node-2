import logging
from pathlib import Path
import ldap
from django_auth_ldap.backend import LDAPBackend
from django_auth_ldap.config import LDAPSearch
from .base import env

logger = logging.getLogger("django_auth_ldap")


BASE_DIR = Path(__file__).resolve(strict=True).parent.parent.parent


ldap.set_option(ldap.OPT_X_TLS_REQUIRE_CERT, ldap.OPT_X_TLS_NEVER)


class MultiOULDAPBackend(LDAPBackend):
    def authenticate_ldap_user(self, ldap_user, password):
        username = ldap_user._username.upper().strip()
        base_dns = [
            env("LDAP_ASU_USER_SEARCH"),
            env("LDAP_STUDENT_USER_SEARCH"),
            env("LDAP_STAFF_USER_SEARCH"),
            env("LDAP_FACULTY_USER_SEARCH"),
        ]
        logger.info(f"Base DNS {base_dns}")
        logger.info(f"Starting LDAP authentication for user '{username}'")

        for base_dn in base_dns:
            logger.info(f"Trying base DN: {base_dn} for user: {username}")

            search_filter = f"(uid={username})"
            self.settings.USER_SEARCH = LDAPSearch(
                base_dn, ldap.SCOPE_SUBTREE, search_filter
            )
            logger.debug(
                f"LDAP search configured: base_dn={base_dn}, filter={search_filter}"
            )

            try:
                user = ldap_user.authenticate(password)

                if user:
                    logger.info(
                        f"✅ Authenticated user '{username}' from base DN: {base_dn}"
                    )
                    user.ldap_ou = base_dn

                    if user.username.lower().strip() != username.lower():
                        old_username = user.username
                        user.username = username
                        logger.debug(
                            f"Normalized username: '{old_username}' → '{username}'"
                        )

                    user.save()
                    return user

                else:
                    logger.info(f"User '{username}' not found in base DN: {base_dn}")

            except ldap.LDAPError as e:
                logger.error(f"LDAP error for '{username}' in '{base_dn}': {e}")

        logger.warning(
            f"User '{username}' not found in any of the base DNs: {base_dns}"
        )
        return None
