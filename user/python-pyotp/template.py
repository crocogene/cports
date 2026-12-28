pkgname = "python-pyotp"
pkgver = "2.10.0"
pkgrel = 0
build_style = "python_pep517"
make_check_args = [
    "test.py",
]
hostmakedepends = [
    "python-build",
    "python-hatch_vcs",
    "python-hatchling",
    "python-installer",
    "python-setuptools",
]
checkdepends = ["python-pytest"]
pkgdesc = "Python One-Time Password Library"
license = "MIT"
url = "https://github.com/pyotp/pyotp"
source = f"https://files.pythonhosted.org/packages/source/p/pyotp/pyotp-{pkgver}.tar.gz"
sha256 = "d01e9703443616b03c57c700b5cbffd56a1f929c1b0f8f03131bc78c1fca9d3f"


def post_install(self):
    self.install_license("LICENSE")
