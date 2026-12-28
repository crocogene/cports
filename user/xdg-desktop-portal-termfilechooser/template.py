pkgname = "xdg-desktop-portal-termfilechooser"
pkgver = "1.4.3"
pkgrel = 1
build_style = "meson"
hostmakedepends = [
    "gettext",
    "glib-devel",
    "meson",
    "pkgconf",
    "scdoc",
]
makedepends = [
    "elogind-devel",
    "inih-devel",
    "xdg-desktop-portal-devel",
]
depends = ["xdg-desktop-portal"]
pkgdesc = "Portal backend service for alternative file choosers"
license = "MIT"
url = "https://github.com/hunkyburrito/xdg-desktop-portal-termfilechooser"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "9d9046778da9da37ab559dbb8f8ec1a28efe050751a21a8c5daa06535a25c5c8"


def post_install(self):
    self.install_license("LICENSE")
    self.uninstall("usr/share/xdg-desktop-portal-termfilechooser/systemd")
