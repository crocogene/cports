pkgname = "python-pyatspi"
pkgver = "2.58.2"
pkgrel = 0
build_style = "meson"
hostmakedepends = ["meson", "pkgconf", "python"]
makedepends = ["python-gobject-devel"]
depends = ["python", "python-gobject", "at-spi2-core"]
pkgdesc = "Python client bindings for D-Bus AT-SPI"
license = "LGPL-2.0-only"
url = "https://gitlab.gnome.org/GNOME/pyatspi2"
source = f"$(GNOME_SITE)/pyatspi/{pkgver[:-2]}/pyatspi-{pkgver}.tar.xz"
sha256 = "24590e5b60fec8dfb59fcd27d2a90de7034060be318ca3f7770e0f984f1f94e2"
# tests need a live D-Bus / AT-SPI registry session
options = ["!check"]
