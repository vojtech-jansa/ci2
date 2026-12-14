"""Django command line entry point."""

import os
import sys


def main(argv):
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "chemistry_site.settings")
    from django.core.management import execute_from_command_line

    execute_from_command_line([sys.argv[0], *argv])


if __name__ == "__main__":
    main(sys.argv[1:])
