pkgname = "remmina"
pkgver = "1.4.43"
pkgrel = 1
build_style = "cmake"
configure_args = [
    "-DCMAKE_BUILD_TYPE=Release",
    "-DCMAKE_INSTALL_PREFIX=/usr",
    "-DCMAKE_INSTALL_LIBDIR=lib",
    f"-DVERSION={pkgver}",
    "-DWITH_APPINDICATOR=ON",
    "-DWITH_AVAHI=ON",
    "-DWITH_FREERDP3=ON",
    "-DWITH_GCRYPT=ON",
    "-DWITH_LIBSSH=ON",
    "-DWITH_PTHREAD=ON",
    "-DWITH_TELEPATHY=OFF",
    "-DWITH_VTE=ON",
    "-DWITH_ZLIB=ON",
    "-DWITH_KF5WALLET=OFF",
    "-DWITH_KF6WALLET=OFF",
    "-DWITH_CUPS=OFF",
    "-DWITH_LIBSECRET=ON",
    "-DWITH_SPICE=ON",
    "-DWITH_WWW=OFF",
    "-DWITH_PYTHONLIBS=ON",
]
hostmakedepends = [
    "cmake",
    "freerdp",
    "gettext",
    "ninja",
    "pkgconf",
    "shared-mime-info",
    "xdg-utils",
]
makedepends = [
    "avahi-devel",
    "avahi-ui-devel",
    "curl-devel",
    "freerdp-devel",
    "fuse-devel",
    "gtk+3-devel",
    "json-glib-devel",
    "libayatana-appindicator-devel",
    "libgcrypt-devel",
    "libsecret-devel",
    "libsodium-devel",
    "libssh-devel",
    "libvncserver-devel",
    "libxkbfile-devel",
    "openssl4-devel",
    "python-devel",
    "spice-gtk-devel",
    "spice-protocol",
    "usbredir-devel",
    "vte-gtk3-devel",
    "zlib-ng-compat-devel",
]
depends = [
    "desktop-file-utils",
    "hicolor-icon-theme",
]
pkgdesc = "GTK remote desktop client with SPICE support"
license = "GPL-2.0-or-later"
url = "https://www.remmina.org"
source = f"https://gitlab.com/Remmina/Remmina/-/archive/v{pkgver}/Remmina-v{pkgver}.tar.bz2"
sha256 = "0348903f49ec762149d7639b0677873ba12c319e4987528fd15800e18dca029c"
# Upstream does not provide a usable test suite.
options = ["!check"]


def post_install(self):
    self.install_license("COPYING")
    print("Installed desktop files:")
    for f in self.destdir.rglob("*.desktop"):
        print(f.relative_to(self.destdir))
