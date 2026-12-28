pkgname = "python-zxcvbn"
pkgver = "4.5.0"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Realistic password strength estimator"
license = "MIT"
url = "https://github.com/dwolfhub/zxcvbn-python"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "5e4efc8c9ef2a50220fb627066e4b698482643070ab2a51e020bd85957595271"


def post_install(self):
    self.install_license("LICENSE.txt")
