from collections import namedtuple
import os
import re

from rpmlint.checks.AbstractCheck import AbstractCheck


NumericPrefixRule = namedtuple('NumericPrefixRule', ('name', 'path_re', 'name_re'))


class NumericPrefixCheck(AbstractCheck):
    """
    Check that configuration drop-in files in selected directories follow
    the numeric-prefix naming convention (e.g. 99-foo.conf).
    """

    def __init__(self, config, output):
        super().__init__(config, output)
        rules = self.config.configuration.get('NumericPrefixCheck', {})
        self.rules = []
        for name, rule in rules.items():
            if not isinstance(rule, dict):
                continue

            path_pattern = rule.get('path')
            name_pattern = rule.get('name')
            if not path_pattern or not name_pattern:
                continue

            path_re = re.compile(path_pattern)
            name_re = re.compile(name_pattern)

            self.rules.append(NumericPrefixRule(name=name, path_re=path_re, name_re=name_re))

    def check(self, pkg):
        if pkg.is_source or not self.rules:
            return

        for fname in pkg.files:
            basename = os.path.basename(fname)
            for rule in self.rules:
                if not rule.path_re.fullmatch(fname):
                    continue
                if not rule.name_re.fullmatch(basename):
                    self.output.add_info('W', pkg,
                                         'dropin-without-numeric-prefix',
                                         fname, f'({rule.name})')
                break
