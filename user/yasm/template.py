pkgname = "yasm"
pkgver = "1.3.0"
pkgrel = 0
build_style = "gnu_configure"
configure_gen = []
pkgdesc = "Rewrite of the NASM assembler"
license = (
    "BSD-3-Clause AND Artistic-1.0 AND GPL-2.0-or-later AND LGPL-2.1-or-later"
)
url = "https://yasm.tortall.net"
source = f"https://github.com/yasm/yasm/releases/download/v{pkgver}/yasm-{pkgver}.tar.gz"
sha256 = "3dce6601b495f5b3d45b59f7d2492a340ee7e84b5beca17e48f862502bd5603f"


def post_install(self):
    # the shared library and headers are not shipped, the yasm binary links libyasm statically
    self.uninstall("usr/lib")
    self.uninstall("usr/include")
    self.install_license("COPYING")
    self.install_license("BSD.txt")
    self.install_license("Artistic.txt")
