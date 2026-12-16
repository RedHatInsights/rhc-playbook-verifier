import os
import tempfile

# Try to use the special /var/lib/ directory.
STATE_DIR = "/var/lib/rhc-playbook-verifier"

if os.geteuid() == 0 and os.path.isdir(STATE_DIR):
    TEMP_DIR = STATE_DIR
    TEMP_DIR_PREFIX = "files-"
    TEMP_DIR_GPG_PREFIX = "gpg-"
else:
    TEMP_DIR = tempfile.gettempdir()
    TEMP_DIR_PREFIX = "rhc-playbook-verifier-files-"
    TEMP_DIR_GPG_PREFIX = "rhc-playbook-verifier-gpg-"
