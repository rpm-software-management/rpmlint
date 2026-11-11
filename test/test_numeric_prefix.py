from mockdata.mock_numeric_prefix import (
    DracutBadPackage,
    DracutGoodPackage,
    IrrelevantPackage,
    SysctlBadPackage,
    SysctlGoodPackage,
)
import pytest
from rpmlint.checks.NumericPrefixCheck import NumericPrefixCheck
from rpmlint.filter import Filter

from Testing import CONFIG


@pytest.fixture(scope='function', autouse=True)
def numericprefixcheck():
    CONFIG.info = True
    output = Filter(CONFIG)
    test = NumericPrefixCheck(CONFIG, output)
    return output, test


@pytest.mark.parametrize('package', [SysctlBadPackage, DracutBadPackage])
def test_numeric_prefix_bad(package, numericprefixcheck):
    output, test = numericprefixcheck
    test.check(package)
    out = output.print_results(output.results)
    assert 'W: dropin-without-numeric-prefix' in out


@pytest.mark.parametrize('package', [SysctlGoodPackage, DracutGoodPackage])
def test_numeric_prefix_good(package, numericprefixcheck):
    output, test = numericprefixcheck
    test.check(package)
    out = output.print_results(output.results)
    assert 'W: dropin-without-numeric-prefix' not in out


@pytest.mark.parametrize('package', [IrrelevantPackage])
def test_numeric_prefix_irrelevant(package, numericprefixcheck):
    output, test = numericprefixcheck
    test.check(package)
    out = output.print_results(output.results)
    assert 'W: dropin-without-numeric-prefix' not in out
