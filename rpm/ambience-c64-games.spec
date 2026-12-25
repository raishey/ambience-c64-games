Name:       ambience-c64-games
Version:    1.11.0
Release:    1
Summary:    C64 Games ambience pack for Sailfish OS (Callback 8020)
License:    MIT
BuildArch:  noarch
URL:        https://github.com/raishey/ambience-c64-games

%description
C64 Games ambience pack: 28 Sailfish OS ambiences inspired by iconic Commodore 64 games, 14 modern retro and classic C64 pairs (Impossible Mission, The Last Ninja, Boulder Dash, Bruce Lee, Bubble Bobble, Turrican, Beach-Head Air Attack, Beach-Head Fortress, Fort Apocalypse, Archon, Pitstop, Raid over Moscow, Karateka, and Commando, each in both modern retro and classic C64 versions).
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
* Fri Dec 25 2026 Steve Hebert <steve.hebert@gmail.com> - 1.11.0-1
- Add Impossible Mission (C64), the classic C64 capture (accent #7CD3CD).
- Add The Last Ninja (C64), the classic C64 capture (accent #AFF8A6).
- Add Bubble Bobble (C64), the classic C64 capture (accent #E3E76E).
- Add Turrican (C64), the classic C64 capture (accent #3C39A9) (28 ambiences total, 14 modern retro and classic C64 pairs).
- Bump hidden CallRack version marker X-CallRack-Version to 1.11.0.

* Fri Dec 25 2026 Steve Hebert <steve.hebert@gmail.com> - 1.10.0-1
- Remove the Jumpman ambience (c64-jumpman) (24 ambiences total).
- Bump hidden CallRack version marker X-CallRack-Version to 1.10.0.

* Fri Dec 25 2026 Steve Hebert <steve.hebert@gmail.com> - 1.9.0-1
- Add Commando, the modern retro scene (accent #3C39A9).
- Add Commando (C64), the classic C64 capture (25 ambiences total).
- Bump hidden CallRack version marker X-CallRack-Version to 1.9.0.

* Fri Dec 25 2026 Steve Hebert <steve.hebert@gmail.com> - 1.8.0-1
- Add Karateka, the modern retro scene (accent #D7CDD6).
- Add Karateka (C64), the classic C64 capture (23 ambiences total).
- Bump hidden CallRack version marker X-CallRack-Version to 1.8.0.

* Fri Dec 25 2026 Steve Hebert <steve.hebert@gmail.com> - 1.7.0-1
- Add Raid over Moscow, the modern retro scene (accent #D0BE68).
- Add Raid over Moscow (C64), the classic C64 capture (21 ambiences total).
- Bump hidden CallRack version marker X-CallRack-Version to 1.7.0.

* Fri Dec 25 2026 Steve Hebert <steve.hebert@gmail.com> - 1.6.0-1
- Add Pitstop, the modern retro scene (accent #D9BE6C).
- Add Pitstop (C64), the classic C64 capture (19 ambiences total).
- Bump hidden CallRack version marker X-CallRack-Version to 1.6.0.

* Fri Dec 25 2026 Steve Hebert <steve.hebert@gmail.com> - 1.5.0-1
- Add Archon, the modern retro scene (accent #F2D685).
- Add Archon (C64), the classic C64 capture (17 ambiences total).
- Bump hidden CallRack version marker X-CallRack-Version to 1.5.0.

* Fri Dec 25 2026 Steve Hebert <steve.hebert@gmail.com> - 1.4.0-1
- Add Fort Apocalypse, the modern retro scene (accent #B79BE0).
- Add Fort Apocalypse (C64), the classic C64 capture (15 ambiences total).
- Bump hidden CallRack version marker X-CallRack-Version to 1.4.0.

* Fri Dec 25 2026 Steve Hebert <steve.hebert@gmail.com> - 1.3.0-1
- Replace the Bruce Lee artwork with the modern retro Bruce Lee scene (accent #F3C343).
- Add Bruce Lee (C64), the classic C64 capture (13 ambiences total).
- Bump hidden CallRack version marker X-CallRack-Version to 1.3.0.

* Fri Dec 25 2026 Steve Hebert <steve.hebert@gmail.com> - 1.2.0-1
- Replace the Boulder Dash artwork with the modern retro Boulder Dash scene (accent #EEDFCA).
- Add Boulder Dash (C64), the classic C64 capture (12 ambiences total).
- Bump hidden CallRack version marker X-CallRack-Version to 1.2.0.

* Fri Dec 25 2026 Steve Hebert <steve.hebert@gmail.com> - 1.1.0-1
- Add 4 Beach-Head ambiences: Beach-Head: Air Attack (C64), Beach-Head: Fortress (C64), Beach-Head: Air Attack, Beach-Head: Fortress (11 ambiences total).
- Bump hidden CallRack version marker X-CallRack-Version to 1.1.0.

* Fri Dec 25 2026 Steve Hebert <steve.hebert@gmail.com> - 1.0.0-1
- Initial release: C64 Games ambience pack (7 ambiences).
- Add hidden CallRack version marker /usr/share/applications/ambience-c64-games.desktop (NoDisplay=true, X-CallRack-Version=1.0.0).
