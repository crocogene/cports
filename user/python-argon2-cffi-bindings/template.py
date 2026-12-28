pkgname = "python-argon2-cffi-bindings"
pkgver = "25.1.0"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-cffi",
    "python-installer",
    "python-setuptools_scm",
    "python-wheel",
]
makedepends = [
    "argon2-devel",
    "python-devel",
]
depends = [
    "python-cffi",
]
checkdepends = [
    "python-pytest",
]
pkgdesc = "Low-level CFFI bindings for Argon2"
license = "MIT"
url = "https://github.com/hynek/argon2-cffi-bindings"
source = f"https://files.pythonhosted.org/packages/source/a/argon2_cffi_bindings/argon2_cffi_bindings-{pkgver}.tar.gz"
sha256 = "b957f3e6ea4d55d820e40ff76f450952807013d361a65d7f28acc0acbf29229d"
env = {
    "ARGON2_CFFI_USE_SYSTEM": "1",
}


def post_install(self):
    self.install_license("LICENSE")
