Name:           opencloud-desktop-shell-integration-nautilus
Version:        1.0.0
Release:        %{autorelease}
Summary:        OpenCloud desktop extension for GNOME, Cinammon and MATE

License:        GPL-2.0-or-later
URL:            https://github.com/opencloud-eu/desktop-shell-integration-nautilus
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  opencloud-desktop-shell-integration-resources
Requires:       opencloud-desktop-shell-integration-resources
BuildArch:      noarch

%description
An OpenCloud desktop Python extension for Nautilus and its forks Nemo and
Caja to provide shell integration for the OpenCloud Desktop for the GNOME,
Cinnamon and MATE desktop environments.

%prep
%autosetup -p1 -n desktop-shell-integration-nautilus-%{version}


%build
%cmake
%cmake_build


%install
%cmake_install


%files
%license COPYING
%doc README.md
%dir %{_datadir}/nautilus-python/extensions/
%{_datadir}/nautilus-python/extensions/syncstate-OpenCloud.py
%dir %{_datadir}/nemo-python/extensions/
%{_datadir}/nemo-python/extensions/syncstate-OpenCloud.py
%dir %{_datadir}/caja-python/extensions/
%{_datadir}/caja-python/extensions/syncstate-OpenCloud.py

%changelog
%autochangelog
