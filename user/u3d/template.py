pkgname = "u3d"
pkgver = "1.5.2"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DBUILD_TESTING=ON",
    "-DU3D_BUILD_IDTF_TO_U3D_BIN=OFF",
    "-DU3D_BUILD_LIBIDTF_TEST=ON",
    "-DU3D_BUILD_STATIC_IDTF_LIB=OFF",
    "-DU3D_INSTALL_HEADERS=ON",
    "-DU3D_INSTALL_LIBS=ON",
    "-DU3D_USE_SYSTEM_EXTERNAL_LIBS=ON",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "libjpeg-turbo-devel",
    "libpng-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "Universal 3D IDTF to U3D converter library"
license = "Apache-2.0"
url = "https://github.com/alemuntoni/u3d"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "7a5d2254a4f0bd6e378293cb765149a7fd231495a490b4bc79f1bfa11c365c0d"


def post_install(self):
    # MeshLab includes <IDTF/Converter.h> (as in the upstream source tree)
    self.install_file("IDTF/Converter.h", "usr/include/IDTF")
