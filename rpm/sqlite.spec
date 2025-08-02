Name:           sqlite
Version:        3.50.1
Release:        1
Summary:        SQLite for Sailfish Os
License:        GPLv3
URL:            https://github.com/edp17/sqlite-arm32
Source0:        %{name}-%{version}.tar.gz

%description
SQLite is a C-language library that implements a small, fast, self-contained, 
high-reliability, full-featured, SQL database engine. SQLite is the most 
used database engine in the world. SQLite is built into all mobile phones 
and most computers and comes bundled inside countless other applications 
that people use every day. https://sqlite.org/

%prep
%setup

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}/usr/local/bin
mkdir -p %{buildroot}/usr/local/lib/pkgconfig
mkdir -p %{buildroot}/usr/local/share/man/man1
mkdir -p %{buildroot}/usr/local/include
cp binary/sqlite3 %{buildroot}/usr/local/bin/sqlite3
cp config/sqlite3.pc %{buildroot}/usr/local/lib/pkgconfig/sqlite3.pc
cp binary/libsqlite3.a %{buildroot}/usr/local/lib/libsqlite3.a
cp binary/libsqlite3.so.3.50.1 %{buildroot}/usr/local/lib/libsqlite3.so.3.50.1
cp docs/sqlite3.1 %{buildroot}/usr/local/share/man/man1/sqlite3.1
cp docs/sqlite3ext.h %{buildroot}/usr/local/include/sqlite3ext.h
cp docs/sqlite3.h %{buildroot}/usr/local/include/sqlite3.h
chmod +x %{buildroot}/usr/local/bin/sqlite3
ln -s libsqlite3.so.3.50.1 %{buildroot}/usr/local/lib/libsqlite3.so
ln -s libsqlite3.so.3.50.1 %{buildroot}/usr/local/lib/libsqlite3.so.0

%clean
rm -rf $RPM_BUILD_ROOT

%post

%files
%defattr(-,root,root,-)
/usr/local/bin/sqlite3
/usr/local/lib/pkgconfig/sqlite3.pc
/usr/local/lib/libsqlite3.a
/usr/local/lib/libsqlite3.so.3.50.1
/usr/local/share/man/man1/sqlite3.1
/usr/local/include/sqlite3ext.h
/usr/local/include/sqlite3.h
/usr/local/lib/libsqlite3.so
/usr/local/lib/libsqlite3.so.0
