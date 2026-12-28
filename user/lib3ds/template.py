pkgname = "lib3ds"
pkgver = "1.3.0"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--disable-static",
]
# the tarball ships a pre-generated configure script
configure_gen = []
hostmakedepends = [
    "pkgconf",
]
makedepends = []
pkgdesc = "Library for reading and writing Autodesk 3DS files"
license = "GPL-2.0-only"
url = "https://code.google.com/archive/p/lib3ds"
source = "https://storage.googleapis.com/google-code-archive-downloads/v2/code.google.com/lib3ds/lib3ds-1.3.0.zip>lib3ds-1.3.0.zip"
sha256 = "f5b00c302955a67fa5fb1f2d3f2583767cdc61fdbc6fd843c0c7c9d95c5629e3"
# no test suite upstream
options = ["!check"]


@split("devel")
def _(self):
    return self.default_devel()
