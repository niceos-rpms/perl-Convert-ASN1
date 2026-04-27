# RU: Опциональные тесты (Data::Dumper).
# EN: Optional tests (Data::Dumper).
%bcond_without perl_Convert_ASN1_optional_tests

Name:           perl-Convert-ASN1
Version:        0.34
Release:        1%{?dist}
Summary:        ASN.1 encode/decode library
Summary(ru):    Библиотека ASN.1 для кодирования/декодирования
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Convert-ASN1
Source0:        https://cpan.metacpan.org/authors/id/T/TI/TIMLEGGE/Convert-ASN1-%{version}.tar.gz

# RU: Запуск тестов из read-only директории (используем временные файлы вывода).
# EN: Run tests from a read-only directory (use temporary output files).
Patch0:         https://src.fedoraproject.org/rpms/perl-Convert-ASN1/raw/rawhide/f/Convert-ASN1-0.27-Use-temporary-output-files-for-tests.patch

BuildArch:      noarch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: Сборочные зависимости.
# EN: Build dependencies.
BuildRequires:  coreutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

# RU: Runtime-зависимости (достаточно как BuildRequires для сборки) + тесты.
# EN: Runtime deps (BuildRequires are sufficient for build) + tests.
BuildRequires:  perl(bytes)
BuildRequires:  perl(Carp)
BuildRequires:  perl(constant)
BuildRequires:  perl(Encode)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(POSIX)
BuildRequires:  perl(Socket)
BuildRequires:  perl(Time::Local)
BuildRequires:  perl(utf8)
BuildRequires:  perl(vars)

BuildRequires:  perl(File::Temp)
BuildRequires:  perl(IO::Socket)
BuildRequires:  perl(Math::BigInt) >= 1.997
BuildRequires:  perl(Test::More) >= 0.90
%if %{with perl_Convert_ASN1_optional_tests}
BuildRequires:  perl(Data::Dumper)
%endif

# RU: Runtime зависимости пакета.
# EN: Package runtime dependencies.
Requires:       perl(Carp)
Requires:       perl(Encode)
Requires:       perl(POSIX)
Requires:       perl(Time::Local)
Requires:       perl(utf8)
Suggests:       perl(bytes)

# RU: Убираем “недоопределённую” авто-зависимость.
# EN: Exclude an auto-generated unversioned dependency.
%global __requires_exclude %{?__requires_exclude:%{__requires_exclude}|}^perl\\(Math::BigInt\\)$

%description
Convert::ASN1 encodes and decodes ASN.1 data structures using BER/DER rules.

%description -l ru
Convert::ASN1 кодирует и декодирует структуры ASN.1 по правилам BER/DER.
Используется в LDAP/PKI и других случаях, где встречается ASN.1.

%package        tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
BuildArch:      noarch
Requires:       %{name} = %{version}-%{release}
Requires:       perl-Test-Harness
Requires:       perl(Math::BigInt) >= 1.997
%if %{with perl_Convert_ASN1_optional_tests}
Requires:       perl(Data::Dumper)
%endif

%description -n %{name}-tests
Tests from %{name}-%{version}. Execute them with "%{_libexecdir}/%{name}/test".

%description -l ru -n %{name}-tests
Тесты из %{name}-%{version}. Запуск: "%{_libexecdir}/%{name}/test".

%prep
%autosetup -n Convert-ASN1-%{version} -p1

# RU: Нормализуем shebang тестов для корректного распознавания.
# EN: Normalize test shebangs for correct detection.
for F in t/*.t; do
    perl -i -MConfig -ple 'print $Config{startperl} if $. == 1 && !s{\A#!.*perl\b}{$Config{startperl}}' "$F"
    chmod +x "$F"
done

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install
%perl_process_packlist
%perl_gen_filelist

# RU: Устанавливаем тесты в libexec (подпакет tests).
# EN: Install tests into libexec (tests subpackage).
mkdir -p %{buildroot}%{_libexecdir}/%{name}
cp -a t %{buildroot}%{_libexecdir}/%{name}

cat > %{buildroot}%{_libexecdir}/%{name}/test << 'EOF'
#!/bin/sh
cd %{_libexecdir}/%{name} && exec prove -I . -j "$(getconf _NPROCESSORS_ONLN)"
EOF
chmod +x %{buildroot}%{_libexecdir}/%{name}/test

%{_fixperms} -c %{buildroot}

%check
unset YYDEBUG
export HARNESS_OPTIONS=j$(perl -e 'if ($ARGV[0] =~ /.*-j([0-9][0-9]*).*/) {print $1} else {print 1}' -- '%{?_smp_mflags}')
make test

%files -f %{name}.files
%license LICENSE
%doc ChangeLog OldChanges README.md examples/

%files -n %{name}-tests
%{_libexecdir}/%{name}

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 0.34-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
