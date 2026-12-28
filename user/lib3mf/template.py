pkgname = "lib3mf"
pkgver = "2.5.0"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DUSE_INCLUDED_ZLIB=OFF",
    "-DUSE_INCLUDED_LIBZIP=OFF",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "libzip-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "Implementation of the 3D Manufacturing Format"
license = "BSD-3-Clause"
url = "https://github.com/3MFConsortium/lib3mf"
source = f"{url}/releases/download/v{pkgver}/lib3mf-{pkgver}-source-with-submodules.zip"
sha256 = "46914f7c7a82ee0839fdd09b339daf621540d5c8d8904b2a0449fd67353dd7cb"


def post_install(self):
    self.install_license("LICENSE")


@split("devel")
def _(self):
    return self.default_devel()
