pkgname = "pass-import"
pkgver = "3.5"
pkgrel = 0
build_style = "python_pep517"
make_check_args = [
    "--deselect=tests/imports/test_parse.py::TestParse::test_import_gnome_keyring",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = [
    "python-cryptography",
    "python-magic",
    "python-pykeepass",
    "python-pyyaml",
    "python-requests",
    "python-secretstorage",
    "python-zxcvbn",
]
checkdepends = [
    "password-store",
    "python-jsonpath-ng",
    "python-pytest",
    *depends,
]
pkgdesc = "Tool for exchanging data between password managers"
license = "GPL-3.0-or-later"
url = "https://github.com/roddhjav/pass-import"
source = f"https://github.com/roddhjav/pass-import/releases/download/v{pkgver}/pass-import-{pkgver}.tar.gz"
sha256 = "fb0adf7f73b13e4006bb5327e0a97428de059af2006fe32768445c0f949c0cd7"


def post_install(self):
    self.uninstall("usr/lib/python*/site-packages/usr", glob=True)
