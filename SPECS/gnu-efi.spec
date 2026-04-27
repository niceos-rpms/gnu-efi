Name:           gnu-efi
Version:        3.0.18
Release:        1%{?dist}
Summary:        Development of EFI applications for the GNU platform
Summary(ru):    Разработка EFI-приложений для платформы GNU

License:        BSD-2-Clause
URL:            https://sourceforge.net/projects/gnu-efi
Source0:        https://downloads.sourceforge.net/project/gnu-efi/%{name}-%{version}.tar.bz2

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  binutils
BuildRequires:  gcc
BuildRequires:  make

%global debug_package %{nil}

Provides:       gnu-efi-devel = %{version}-%{release}
Provides:       gnu-efi-utils = %{version}-%{release}

%description
GNU EFI is a set of libraries, headers, and helper tools for developing EFI
applications on GNU platforms. It provides the building blocks needed to create
boot loaders and other programs running in the EFI environment, supports multiple
architectures, and aims to be compatible with the EFI specification.

%description -l ru
GNU EFI — набор библиотек, заголовков и утилит для разработки EFI-приложений. Он
предоставляет инструменты для создания загрузчиков и других программ, работающих
в среде EFI, поддерживает различные архитектуры и совместим со спецификацией EFI.

%prep
%autosetup -n %{name}-%{version}

%build
export CFLAGS="${CFLAGS} -ffat-lto-objects"
%make_build
%make_build -C lib
%make_build -C gnuefi
%make_build -C inc

export LDFLAGS=""
%make_build -C apps

%install
%make_install PREFIX=%{_prefix} LIBDIR=%{_libdir} INSTALLROOT=%{buildroot}

%files
%{_includedir}/efi
%{_libdir}/elf_%{_arch}_efi.lds
%{_libdir}/crt0-efi-%{_arch}.o
%{_libdir}/libefi.a
%{_libdir}/libgnuefi.a
%{_libdir}/gnuefi/apps/*
%{_libdir}/pkgconfig/gnu-efi.pc

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 3.0.18-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
