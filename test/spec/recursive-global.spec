Name:           recursive-global
Version:        1.0
Release:        0
Summary:        Spec file that redefines a macro with itself
License:        MIT
URL:            https://github.com/rpm-software-management/rpmlint
BuildArch:      noarch

%global __rpmlint_test_cmd xvfb-run %__rpmlint_test_cmd

%description
Spec file that redefines a macro with itself.

%files

%changelog
