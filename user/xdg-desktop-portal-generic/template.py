pkgname = "xdg-desktop-portal-generic"
pkgver = "4.2.0"
pkgrel = 0
build_style = "cargo"
prepare_after_patch = True
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = [
    "libxkbcommon-devel",
    "pipewire-devel",
    "rust-std",
    "wayland-devel",
]
depends = ["xdg-desktop-portal"]
pkgdesc = "Generic XDG desktop portal backend for Wayland compositors"
license = "MIT OR Apache-2.0"
url = "https://github.com/lamco-admin/xdg-desktop-portal-generic"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "9e8d2fb76ca8f130e9a35d61e6253a6803284a5e625067528bd1e8640b01beb9"

if self.profile.wordsize == 32:
    # rust libc time32 broken interaction with pipewire-rs
    # broken libspa_sys::timespec and pipewire_sys::timespec
    broken = "weird pipewire api stuff"


def install(self):
    from cbuild.util import cargo

    # /usr/libexec is forbidden in Chimera, backends live in /usr/lib
    # (like the other xdg-desktop-portal backends do)
    self.install_file(
        cargo.target_path(self, "xdg-desktop-portal-generic"),
        "usr/lib",
        mode=0o755,
    )
    self.install_file(
        "data/generic.portal", "usr/share/xdg-desktop-portal/portals"
    )
    # from files/: Exec path adjusted, Chimera has no /usr/libexec
    self.install_file(
        self.files_path / "org.freedesktop.impl.portal.desktop.generic.service",
        "usr/share/dbus-1/services",
    )
    self.install_license("LICENSE-MIT")
    self.install_license("LICENSE-APACHE")
