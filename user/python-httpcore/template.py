pkgname = "python-httpcore"
pkgver = "1.0.9"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatch-fancy-pypi-readme",
    "python-hatchling",
    "python-installer",
]
depends = [
    "python",
    "python-certifi",
    "python-h11",
]
pkgdesc = "Minimal low-level HTTP client for Python"
license = "BSD-3-Clause"
url = "https://github.com/encode/httpcore"
source = f"$(PYPI_SITE)/h/httpcore/httpcore-{pkgver}.tar.gz"
sha256 = "6e34463af53fd2ab5d807f399a9b45ea31c3dfa2276f15a2c3f00afff6e176e8"
# test suite expects a live network and extra optional backends
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.md")
