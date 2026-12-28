pkgname = "python-httpx"
pkgver = "0.28.1"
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
    "python-anyio",
    "python-certifi",
    "python-httpcore",
    "python-idna",
]
pkgdesc = "Next generation HTTP client for Python"
license = "BSD-3-Clause"
url = "https://www.python-httpx.org"
source = f"$(PYPI_SITE)/h/httpx/httpx-{pkgver}.tar.gz"
sha256 = "75e98c5f16b0f35b567856f597f06ff2270a374470a5c2392242528e3e3e42fc"
# test suite expects a live network and many optional extras
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.md")
