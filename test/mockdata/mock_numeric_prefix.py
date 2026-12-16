from Testing import get_tested_mock_package


SysctlBadPackage = get_tested_mock_package(
    lazyload=True,
    files={
        '/usr/lib/sysctl.d/foo.conf': {'content': 'net.ipv4.ip_forward = 1\n'},
    },
    header={},
)

SysctlGoodPackage = get_tested_mock_package(
    lazyload=True,
    files={
        '/usr/lib/sysctl.d/99-foo.conf': {'content': 'net.ipv4.ip_forward = 1\n'},
    },
    header={},
)

DracutBadPackage = get_tested_mock_package(
    lazyload=True,
    files={
        '/usr/lib/dracut/dracut.conf.d/custom.conf': {'content': 'add_dracutmodules+=" foo "\n'},
    },
    header={},
)

DracutGoodPackage = get_tested_mock_package(
    lazyload=True,
    files={
        '/usr/lib/dracut/dracut.conf.d/10-custom.conf': {'content': 'add_dracutmodules+=" foo "\n'},
    },
    header={},
)

IrrelevantPackage = get_tested_mock_package(
    lazyload=True,
    files={
        '/usr/share/doc/pkg/foo.conf': {'content': 'some doc\n'},
    },
    header={},
)
