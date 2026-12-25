Name:       ambience-c64-games
Version:    1.0.0
Release:    1
Summary:    C64 Games ambience pack for Sailfish OS (Callback 8020)
License:    MIT
BuildArch:  noarch
URL:        https://github.com/raishey/ambience-c64-games

%description
C64 Games ambience pack: 7 Sailfish OS ambiences inspired by iconic Commodore 64 games (Impossible Mission, The Last Ninja, Boulder Dash, Bruce Lee, Bubble Bobble, Turrican, Jumpman).
Pure data, self-contained, no extra dependencies. Installs the ambience
bundles to /usr/share/ambience/ and a hidden CallRack version marker to
/usr/share/applications/ambience-c64-games.desktop (NoDisplay=true, no launcher icon).

%install
install -d %{buildroot}/usr/share/ambience
cp -a ambiences/* %{buildroot}/usr/share/ambience/
find %{buildroot}/usr/share/ambience -type d -exec chmod 755 {} +
find %{buildroot}/usr/share/ambience -type f -exec chmod 644 {} +
install -D -m 0644 ambience-c64-games.desktop %{buildroot}/usr/share/applications/ambience-c64-games.desktop

%post
systemctl-user restart ambienced.service || :

%postun
systemctl-user restart ambienced.service || :

%files
%defattr(-,root,root,-)
/usr/share/ambience/*
/usr/share/applications/ambience-c64-games.desktop

%changelog
* Fri Dec 25 2026 Steve Hebert <steve.hebert@gmail.com> - 1.0.0-1
- Initial release: C64 Games ambience pack (7 ambiences).
- Add hidden CallRack version marker /usr/share/applications/ambience-c64-games.desktop (NoDisplay=true, X-CallRack-Version=1.0.0).
