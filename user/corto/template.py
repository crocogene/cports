pkgname = "corto"
pkgver = "2026.12_git20261204"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DBUILD_TESTING=ON",
]
hostmakedepends = [
    "cmake",
    "ninja",
]
pkgdesc = "Mesh compression library designed for rendering and speed"
license = "MIT"
url = "https://github.com/cnr-isti-vclab/corto"
source = f"{url}/archive/e6dda837aada67d3d1a7bece218b9aa156a1777e.tar.gz"
sha256 = "0e6e780bff3a2cb0601d54e44d1e4073aaf1a4c3668c4b8b04378a92e25bed63"
# trap-based integer sanitizer traps on the test's unsigned 64-bit hash wraparound
hardening = ["!int"]


def post_install(self):
    self.install_license("LICENSE.txt")
