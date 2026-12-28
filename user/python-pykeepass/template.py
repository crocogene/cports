pkgname = "python-pykeepass"
pkgver = "4.2.0"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = [
    "python-argon2-cffi",
    "python-construct",
    "python-lxml",
    "python-pycryptodomex",
    "python-pyotp",
]
checkdepends = [*depends]
pkgdesc = "Python library to interact with KeePass databases"
license = "GPL-3.0-or-later"
url = "https://github.com/libkeepass/pykeepass"
source = f"https://github.com/libkeepass/pykeepass/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "d63b86615d7b1c170b54fe1488c87ad7cc75e7bb6ae660fae133edc75f4325e6"


def check(self):
    self.do("python", "tests/tests.py", env={"PYTHONPATH": "."})
