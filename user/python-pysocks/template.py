pkgname = "python-pysocks"
pkgver = "1.7.1"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python"]
pkgdesc = "SOCKS4/4a/5 proxy connector for Python"
license = "MIT"
url = "https://github.com/Anorov/PySocks"
source = f"$(PYPI_SITE)/P/PySocks/PySocks-{pkgver}.tar.gz"
sha256 = "3f8804571ebe159c380ac6de37643bb4685970655d3bba243530d6558b799aa0"
# the tests drive a bundled 3proxy binary from the sdist
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
