%global commit 8ba7ea77e165c14ecfbfd7a8a8a6701a207415f2
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global snapdate 20261204

Name:           folio
Version:        0~git%{snapdate}.%{shortcommit}
Release:        1%{?dist}
Summary:        Qt Quick file manager for Omarchy
License:        MIT
URL:            https://github.com/omacom/folio
Source0:        %{url}/archive/%{commit}.tar.gz#/%{name}-%{commit}.tar.gz

BuildRequires:  cmake >= 3.21
BuildRequires:  cmake-rpm-macros
BuildRequires:  desktop-file-utils
BuildRequires:  gcc-c++
BuildRequires:  ninja-build
BuildRequires:  pkgconf-pkg-config
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(zlib)

# QML plugins and platform support are loaded at runtime.
Requires:       qt6-qtdeclarative%{?_isa}
Requires:       qt6-qtsvg%{?_isa}
Requires:       qt6-qtwayland%{?_isa}
Recommends:     qt6-qtimageformats%{?_isa}
Recommends:     qt6-qtmultimedia%{?_isa}
Recommends:     qt6-qtpdf%{?_isa}

%description
Folio is a Qt Quick file manager with column, list and grid views, file
previews and a split pane. It also provides an XDG Desktop Portal
FileChooser backend.

%prep
%autosetup -n %{name}-%{commit}

%build
%cmake -G Ninja -DBUILD_TESTING=OFF -DCMAKE_INSTALL_DOCDIR=%{_docdir}/%{name}
%cmake_build

%install
%cmake_install

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/folio.desktop \
    %{buildroot}%{_datadir}/applications/folio-chooser.desktop

%files
%license %{_licensedir}/%{name}/LICENSE
%doc %{_docdir}/%{name}/
%{_bindir}/folio
%{_datadir}/applications/folio.desktop
%{_datadir}/applications/folio-chooser.desktop
%{_datadir}/icons/hicolor/scalable/apps/folio.svg
%{_datadir}/dbus-1/services/org.freedesktop.FileManager1.service
%{_datadir}/dbus-1/services/org.freedesktop.impl.portal.desktop.folio.service
%dir %{_datadir}/xdg-desktop-portal
%dir %{_datadir}/xdg-desktop-portal/portals
%{_datadir}/xdg-desktop-portal/portals/folio.portal
%{_datadir}/folio/
