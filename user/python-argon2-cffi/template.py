pkgname = "python-argon2-cffi"
pkgver = "25.1.0"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatch-fancy-pypi-readme",
    "python-hatch_vcs",
    "python-hatchling",
    "python-installer",
]
depends = [
    "python-argon2-cffi-bindings",
]
checkdepends = [
    "python-argon2-cffi-bindings",
    "python-hypothesis",
    "python-pytest",
]
pkgdesc = "CFFI-based Argon2 bindings for Python"
license = "MIT"
url = "https://argon2-cffi.readthedocs.io"
source = f"https://files.pythonhosted.org/packages/source/a/argon2-cffi/argon2_cffi-{pkgver}.tar.gz"
sha256 = "694ae5cc8a42f4c4e2bf2ca0e64e51e23a040c6a517a85074683d3959e1346c1"


def post_install(self):
    self.install_license("LICENSE")
