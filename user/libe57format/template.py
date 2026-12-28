pkgname = "libe57format"
pkgver = "3.5.0"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DBUILD_SHARED_LIBS=ON",
    "-DE57_USE_EXTERNAL_GTEST=ON",
    # cbuild manages LTO itself via hardening
    "-DE57_RELEASE_LTO=OFF",
]
make_check_args = [
    "--output-on-failure",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "xerces-c-devel",
]
checkdepends = [
    "gtest-devel",
]
pkgdesc = "ASTM E57 lidar point cloud and CAD data format library"
license = "BSL-1.0"
url = "https://github.com/asmaloney/libE57Format"
source = [
    f"{url}/archive/refs/tags/v{pkgver}.tar.gz",
    "https://github.com/asmaloney/libE57Format-test-data/archive/refs/heads/main.tar.gz>libE57Format-test-data.tar.gz",
]
# the data repo is placed next to the source tree so CMake's find_path
# (which searches the source dir, its parent and grandparent) can find it
source_paths = [
    ".",
    "libE57Format-test-data",
]
sha256 = [
    "57020c10e5711be87c60f99c60394b86e333236187f7de90374da02394d3ec4b",
    "69382e0ab721b80708ce4fe4190921a9c290acb8fff69ede7e5d054a9b1fb404",
]
# trap-based UBSan integer hardening SIGILLs inside the library
hardening = ["!int"]


def post_install(self):
    self.install_license("LICENSE.md")


@split("devel")
def _(self):
    return self.default_devel()
