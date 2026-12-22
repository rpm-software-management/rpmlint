from setuptools import setup


# data_files is not accepted under [tool.setuptools] in pyproject.toml, so the
# manual pages are installed from here.
setup(
    data_files=[
        ('share/man/man1', ['docs/rpmlint.1', 'docs/rpmdiff.1']),
        ('share/man/man5', ['docs/rpmlintrc.5']),
    ],
)
