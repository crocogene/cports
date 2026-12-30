pkgname = "niri-mod"
pkgver = "26.12_git20261210"
pkgrel = 0
# head of the focus-lock branch (rebased on upstream v26.12)
_commit = "cac796730f3ebf5d27c8c97e40bfcccc4dcf969e"
build_style = "cargo"
make_build_args = [
    "--no-default-features",
    "--features",
    "dbus,dinit,xdp-gnome-screencast",
]
make_check_args = [*make_build_args]
make_check_env = {"XDG_RUNTIME_DIR": "/tmp", "RAYON_NUM_THREADS": "2"}
hostmakedepends = [
    "cargo-auditable",
    "pkgconf",
]
makedepends = [
    "cairo-devel",
    "glib-devel",
    "libdisplay-info-devel",
    "libinput-devel",
    "libseat-devel",
    "libxkbcommon-devel",
    "mesa-devel",
    "pango-devel",
    "pipewire-devel",
    "pixman-devel",
    "rust-std",
    "udev-devel",
]
depends = ["xwayland-satellite"]
checkdepends = ["xkeyboard-config"]
# conflicts with user/niri (same binary/session files); replaces takes over
# its files and the automatic subpackages' equivalents on switch
provides = ["niri=0"]
replaces = ["niri"]
dynamic_shlibs = ["libEGL.so.1"]
pkgdesc = "Scrollable-tiling wayland compositor with focus lock"
license = "GPL-3.0-or-later"
url = "https://github.com/crocogene/niri"
source = f"{url}/archive/{_commit}.tar.gz"
sha256 = "762b414ee315e82d51929b00b048617d6a47b9298d5ab7d5508d5c34c9280948"
# cross: generates completions using host binary
options = ["!cross"]

if self.profile.wordsize == 32:
    # rust libc time32 broken interaction with pipewire-rs
    # broken libspa_sys::timespec and pipewire_sys::timespec
    broken = "weird pipewire api stuff"

# TODO: dinit graphical user session service, --notify-fd, etc


def post_build(self):
    from cbuild.util import cargo

    for shell in ["bash", "fish", "zsh"]:
        with open(self.cwd / f"niri.{shell}", "w") as f:
            self.do(
                cargo.target_path(self, "niri"),
                "completions",
                shell,
                stdout=f,
            )


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "niri"))
    self.install_file("resources/niri.desktop", "usr/share/wayland-sessions")
    self.install_file(
        "resources/niri-portals.conf", "usr/share/xdg-desktop-portal"
    )
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"niri.{shell}", shell, "niri")
