Name:           log-archiver
Version:        1.0
Release:        1%{?dist}
Summary:        Automatic log file compression and archiving tool
License:        MIT
URL:            https://github.com/user-12-24/log-archiver
Source0:        %{name}-%{version}.tar.gz

BuildArch:      noarch

Requires:       gzip
Requires:       sudo
Requires:       bash

%description
Log archiver for course work. Compresses and archives log files.

%prep
%setup -q

%build
# No compilation needed

%install
mkdir -p %{buildroot}/usr/local/bin
mkdir -p %{buildroot}/etc
mkdir -p %{buildroot}/usr/lib/systemd/system
mkdir -p %{buildroot}/etc/sudoers.d

install -m 0755 src/log-archiver %{buildroot}/usr/local/bin/
install -m 0644 config/log-archiver.conf %{buildroot}/etc/
install -m 0644 systemd/log-archiver.service %{buildroot}/usr/lib/systemd/system/
install -m 0644 systemd/log-archiver.timer %{buildroot}/usr/lib/systemd/system/
install -m 0440 package/sudoers.log-archiver %{buildroot}/etc/sudoers.d/

%post
systemctl daemon-reload
systemctl enable log-archiver.timer

%preun
systemctl disable log-archiver.timer

%files
/usr/local/bin/log-archiver
/etc/log-archiver.conf
/usr/lib/systemd/system/log-archiver.service
/usr/lib/systemd/system/log-archiver.timer
/etc/sudoers.d/sudoers.log-archiver

%changelog
* Fri Dec 06 2024 user-12-24 <user-12-24@localhost> - 1.0-1
- Initial release
