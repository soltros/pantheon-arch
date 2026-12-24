# Pantheon source map

All 73 packages in Arch's `pantheon` group, their upstream repositories, latest upstream tag (checked 2026-12-24), and the Arch recipe version this snapshot started from.

Repositories under https://github.com/elementary; notes:
- `switchboard-plug-*` upstream repos were renamed to `settings-*` (for example `switchboard-plug-desktop` -> `settings-desktop`, `switchboard-plug-pantheon-shell` -> `settings-desktop`, `switchboard-plug-onlineaccounts` -> `settings-onlineaccounts`, `switchboard-plug-parental-controls` -> `settings-screentime-limits`).
- `wingpanel-indicator-*` upstream repos were renamed to `panel-*`. `wingpanel-indicator-network` was formerly on Launchpad and is now `elementary/panel-network`.
- `lightdm-pantheon-greeter` builds from `elementary/greeter`; `pantheon-session` from `elementary/session-settings`; `pantheon-settings-daemon` from `elementary/settings-daemon`; `pantheon-notifications` from `elementary/notifications`; `granite7` from `elementary/granite`; `gtk-theme-elementary` from `elementary/stylesheet`; `pantheon-polkit-agent` from `elementary/pantheon-agent-polkit`; `elementary-icon-theme` -> `elementary/icons`; `live-chart` from `elementary/live-chart`.

`recipes/latest/` overlays a newer upstream tag for packages where upstream has moved past Arch's recipe; the rest use `recipes/stable/`.

| Arch package | Upstream repository | Latest upstream tag | Arch recipe | Description |
|---|---|---|---|---|
| `capnet-assist` | https://github.com/elementary/capnet-assist | 9.0.0 | 9.0.0-1 | Captive Portal Assistant |
| `contractor` | https://github.com/elementary/contractor | 9.0.0 | 9.0.0-1 | A desktop-wide extension service |
| `elementary-icon-theme` | https://github.com/elementary/icons | 9.0.0 | 9.0.0-1 | Named, vector icons for elementary OS |
| `elementary-wallpapers` | https://github.com/elementary/wallpapers | 8.0.0 | 8.0.0-2 | Collection of wallpapers for elementary OS |
| `gala` | https://github.com/elementary/gala | 9.0.0 | 8.6.2-4 | The Pantheon Window Manager |
| `granite` | https://github.com/elementary/granite | 6.3.0 | 6.2.0-3 | Library that extends GTK |
| `granite7` | https://github.com/elementary/granite | 7.9.0 | 7.8.1-5 | Library that extends GTK |
| `gtk-theme-elementary` | https://github.com/elementary/stylesheet | 8.2.2 | 8.2.2-2 | elementary GTK theme |
| `lightdm-pantheon-greeter` | https://github.com/elementary/greeter | 8.1.2 | 8.1.2-3 | Pantheon greeter for LightDM |
| `live-chart` | https://github.com/elementary/live-chart | 2.0.0 | 2.0.0-1 | A real-time charting library for Vala and GTK4 based on Cairo |
| `pantheon-appcenter` | https://github.com/elementary/appcenter | 8.5.0 | 8.4.0-1 | App store for Pantheon |
| `pantheon-applications-menu` | https://github.com/elementary/applications-menu | 8.0.4 | 8.0.4-2 | The Pantheon Application Menu |
| `pantheon-bluetooth-daemon` | https://github.com/elementary/bluetooth-daemon | 8.0.0 | 1.1.0-3 | Send and receive files via Bluetooth for Pantheon |
| `pantheon-calculator` | https://github.com/elementary/calculator | 9.0.0 | 9.0.0-2 | The Pantheon Calculator |
| `pantheon-calendar` | https://github.com/elementary/calendar | 9.0.0 | 9.0.0-1 | The Pantheon Calendar |
| `pantheon-camera` | https://github.com/elementary/camera | 9.0.0 | 9.0.0-2 | The Pantheon Camera Application |
| `pantheon-code` | https://github.com/elementary/code | 8.4.0 | 8.4.0-2 | The Pantheon Text Editor |
| `pantheon-default-settings` | https://github.com/elementary/default-settings | 8.1.1 | 8.1.1-5 | Default settings for Pantheon |
| `pantheon-dock` | https://github.com/elementary/dock | 9.1.0 | 8.3.3-2 | A quick app launcher and window switcher for Pantheon |
| `pantheon-feedback` | https://github.com/elementary/feedback | 8.1.1 | 8.1.1-1 | GitHub Issue Reporter for Pantheon |
| `pantheon-files` | https://github.com/elementary/files | 7.3.3 | 7.3.3-2 | The Pantheon File Browser |
| `pantheon-iconbrowser` | https://github.com/elementary/iconbrowser | 8.1.0 | 8.1.0-1 | Browse and search system icons |
| `pantheon-initial-setup` | https://github.com/elementary/initial-setup | 8.0.1 | 8.0.1-2 | New user setup app designed for Pantheon |
| `pantheon-mail` | https://github.com/elementary/mail | 8.0.2 | 8.0.1-3 | Mail app designed for Pantheon |
| `pantheon-maps` | https://github.com/elementary/maps | 9.0.0 | 9.0.0-1 | Map viewer designed for Pantheon |
| `pantheon-monitor` | https://github.com/elementary/monitor | 8.0.1 | 8.0.1-1 | Manage processes and monitor system resources |
| `pantheon-music` | https://github.com/elementary/music | 9.0.0 | 9.0.0-3 | The Pantheon Music Player |
| `pantheon-notifications` | https://github.com/elementary/notifications | 9.0.0 | 8.1.2-2 | Gtk Notifications Server |
| `pantheon-onboarding` | https://github.com/elementary/onboarding | 8.1.0 | 8.1.0-2 | Onboarding app for new users |
| `pantheon-photos` | https://github.com/elementary/photos | 8.0.2 | 8.0.2-2 | The Pantheon Photos Manager |
| `pantheon-polkit-agent` | https://github.com/elementary/pantheon-agent-polkit | 8.1.0 | 8.1.0-1 | Pantheon Polkit Agent |
| `pantheon-quick-settings` | https://github.com/elementary/quick-settings | 1.4.0 | 1.4.0-1 | Quick Settings Indicator |
| `pantheon-screenshot` | https://github.com/elementary/screenshot | 9.0.0 | 9.0.0-2 | The Pantheon Screenshot Tool |
| `pantheon-session` | https://github.com/elementary/session-settings | 9.1.0 | 8.1.0-2 | Session settings for Pantheon |
| `pantheon-settings-daemon` | https://github.com/elementary/settings-daemon | 9.1.0 | 8.5.0-5 | Manage settings and background tasks for Pantheon |
| `pantheon-shortcut-overlay` | https://github.com/elementary/shortcut-overlay | 8.1.0 | 8.1.0-2 | A native, OS-wide shortcut overlay for Pantheon |
| `pantheon-sideload` | https://github.com/elementary/sideload | 6.3.1 | 6.3.1-3 | Flatpak installer for Pantheon |
| `pantheon-tasks` | https://github.com/elementary/tasks | 8.0.0 | 6.3.3-6 | The Pantheon tasks |
| `pantheon-terminal` | https://github.com/elementary/terminal | 8.1.0 | 8.1.0-3 | The Pantheon Terminal Emulator |
| `pantheon-videos` | https://github.com/elementary/videos | 9.0.0 | 9.0.0-3 | The Pantheon Video Player |
| `pantheon-wayland` | https://github.com/elementary/pantheon-wayland | 9.0.0 | 1.1.0-1 | Wayland integration library to the Pantheon Desktop |
| `sound-theme-elementary` | https://github.com/elementary/sound-theme | 1.1.0 | 1.1.0-5 | A set of system sounds for elementary OS |
| `switchboard` | https://github.com/elementary/switchboard | 9.0.0 | 8.0.3-2 | The Pantheon Control Center |
| `switchboard-plug-about` | https://github.com/elementary/settings-system | 8.2.3 | 8.2.3-4 | Switchboard About Plug |
| `switchboard-plug-applications` | https://github.com/elementary/settings-applications | 8.3.1 | 8.3.0-1 | Switchboard Applications Plug |
| `switchboard-plug-bluetooth` | https://github.com/elementary/settings-bluetooth | 8.0.2 | 8.0.2-3 | Switchboard Bluetooth Plug |
| `switchboard-plug-datetime` | https://github.com/elementary/settings-datetime | 9.0.0 | 8.1.0-2 | Switchboard Date & Time Plug |
| `switchboard-plug-desktop` | https://github.com/elementary/settings-desktop | 9.0.0 | 8.3.0-3 | Switchboard Desktop Plug |
| `switchboard-plug-display` | https://github.com/elementary/settings-display | 8.0.3 | 8.0.3-1 | Switchboard Display Plug |
| `switchboard-plug-keyboard` | https://github.com/elementary/settings-keyboard | 9.1.0 | 8.1.1-2 | Switchboard Keyboard Plug |
| `switchboard-plug-locale` | https://github.com/elementary/settings-locale | 8.0.4 | 8.0.3-1 | Switchboard Locale Plug |
| `switchboard-plug-mouse-touchpad` | https://github.com/elementary/settings-mouse-touchpad | 8.1.0 | 8.1.0-1 | Switchboard Mouse & Touchpad Plug |
| `switchboard-plug-network` | https://github.com/elementary/settings-network | 8.2.0 | 8.2.0-2 | Switchboard Network Plug |
| `switchboard-plug-notifications` | https://github.com/elementary/settings-notifications | 8.0.1 | 8.0.1-2 | Switchboard Notifications Plug |
| `switchboard-plug-online-accounts` | https://github.com/elementary/settings-onlineaccounts | 8.0.2 | 8.0.2-4 | Switchboard Online Accounts Plug |
| `switchboard-plug-parental-controls` | https://github.com/elementary/settings-screentime-limits | 8.0.2 | 8.0.1-3 | Switchboard Parental Controls Plug |
| `switchboard-plug-power` | https://github.com/elementary/settings-power | 9.0.0 | 8.1.0-2 | Switchboard Power Plug |
| `switchboard-plug-printers` | https://github.com/elementary/settings-printers | 8.0.2 | 8.0.2-2 | Switchboard Printers Plug |
| `switchboard-plug-security-privacy` | https://github.com/elementary/settings-security-privacy | 8.0.3 | 8.0.2-2 | Switchboard Security & Privacy Plug |
| `switchboard-plug-sharing` | https://github.com/elementary/settings-sharing | 8.0.3 | 8.0.3-3 | Switchboard Sharing Plug |
| `switchboard-plug-sound` | https://github.com/elementary/settings-sound | 8.0.3 | 8.0.3-2 | Switchboard Sound Plug |
| `switchboard-plug-user-accounts` | https://github.com/elementary/settings-useraccounts | 9.0.0 | 8.0.1-4 | Switchboard User Accounts Plug |
| `switchboard-plug-wacom` | https://github.com/elementary/settings-wacom | 9.0.0 | 8.0.2-1 | Switchboard wacom Plug |
| `wingpanel` | https://github.com/elementary/wingpanel | 8.0.4 | 8.0.4-5 | The Pantheon Top Panel |
| `wingpanel-indicator-bluetooth` | https://github.com/elementary/panel-bluetooth | 8.0.0 | 8.0.0-3 | Wingpanel Bluetooth Indicator |
| `wingpanel-indicator-datetime` | https://github.com/elementary/panel-datetime | 2.4.2 | 2.4.2-4 | Date & Time indicator for Wingpanel |
| `wingpanel-indicator-keyboard` | https://github.com/elementary/panel-keyboard | 2.4.2 | 2.4.2-4 | Wingpanel Keyboard Indicator |
| `wingpanel-indicator-network` | https://github.com/elementary/panel-network | 8.0.1 | 8.0.1-3 | Wingpanel Network Indicator |
| `wingpanel-indicator-nightlight` | https://github.com/elementary/panel-nightlight | 2.1.3 | 2.1.3-4 | Wingpanel Nightlight Indicator |
| `wingpanel-indicator-notifications` | https://github.com/elementary/panel-notifications | 7.1.1 | 7.1.1-3 | Notifications indicator for Wingpanel |
| `wingpanel-indicator-power` | https://github.com/elementary/panel-power | 8.0.2 | 8.0.2-3 | Wingpanel Power Indicator |
| `wingpanel-indicator-sound` | https://github.com/elementary/panel-sound | 8.0.3 | 8.0.3-3 | Wingpanel Sound Indicator |
| `xdg-desktop-portal-pantheon` | https://github.com/elementary/portals | 9.0.0 | 8.2.0-1 | Backend implementation for xdg-desktop-portal on Pantheon |
