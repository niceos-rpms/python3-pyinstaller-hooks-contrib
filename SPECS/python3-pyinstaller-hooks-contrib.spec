%global debug_package %{nil}

Name:           python3-pyinstaller-hooks-contrib
Version:        2025.8
Release:        1%{?dist}
Summary:        Additional hooks for PyInstaller, enhancing its functionality
Summary(ru):    Дополнительные хуки для PyInstaller, расширяющие его функциональность

License:        GPL-2.0-or-later
URL:            https://pypi.org/project/pyinstaller-hooks-contrib
Source0:        https://files.pythonhosted.org/packages/71/d6/e5b378b7d4add8c879295c531309b0320e9c07a70458665d091760ffdc87/pyinstaller_hooks_contrib-2025.8.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  python3
BuildRequires:  python3-macros
BuildRequires:  python3-setuptools

Requires:       python3

Provides:       python%{python3_version}dist(pyinstaller-hooks-contrib)

%description
pyinstaller-hooks-contrib provides a community-maintained set of additional
hooks for PyInstaller. These hooks improve packaging support for various Python
libraries and modules, helping ensure packaged applications work correctly with
their dependencies.

%description -l ru
pyinstaller-hooks-contrib — набор дополнительных (community) хуков для
PyInstaller. Эти хуки улучшают поддержку различных библиотек и модулей Python и
помогают корректно упаковывать приложения со специфическими зависимостями, чтобы
собранные исполняемые файлы работали правильно.

%prep
%autosetup -p1 -n pyinstaller_hooks_contrib-%{version}

%build
%py3_build

%install
%py3_install

%files
%{python3_sitelib}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 2025.8-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
