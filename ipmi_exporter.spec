%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name: ipmi_exporter
Version: 1.10.1
Release: 2%{?dist}
Summary: Prometheus exporter for IPMI metrics
License: MIT
URL:     https://github.com/prometheus-community/ipmi_exporter

Source0: https://github.com/prometheus-community/ipmi_exporter/releases/download/v%{version}/%{name}-%{version}.linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default
Source3: https://raw.githubusercontent.com/prometheus-community/%{name}/v%{version}/ipmi_local.yml

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Prometheus exporter for IPMI metrics.

%prep
%setup -q -n %{name}-%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service
install -D -m 644 %{SOURCE3} %{buildroot}%{_sysconfdir}/prometheus/%{name}.yml

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service
%config(noreplace) %{_sysconfdir}/prometheus/%{name}.yml

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 1.10.1-2
- Publish RPMs as GitHub release assets instead of copying them over SSH
- Fix spec typos and normalize summary/changelog
* Thu Apr 09 2026 Ivan Garcia <igarcia@cloudox.org> - 1.10.1-1
- Initial packaging for the 1.10.1 branch
