pkgname = "vcglib"
pkgver = "2026.12_git20261214"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DVCG_BUILD_EXAMPLES=OFF",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "eigen",
]
pkgdesc = "C++ library for mesh and geometry processing"
license = "GPL-3.0-only"
url = "https://github.com/cnr-isti-vclab/vcglib"
source = f"{url}/archive/ad28ec1fd6f88c62416c6c429ed529b4f2f1daf6.tar.gz"
sha256 = "edd8a2005541b0b4497172588cd7f9833f773098d7890d64877e78881546a1e7"
# no test suite upstream; apps/ are examples, not ctest targets
options = ["!check"]
