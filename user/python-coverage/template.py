pkgname = "python-coverage"
pkgver = "7.16.0"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = [
    "python-devel",
]
checkdepends = [
    "python-flaky",
    "python-hypothesis",
    "python-pytest-xdist",
]
pkgdesc = "Code coverage tool for Python"
license = "Apache-2.0"
url = "https://github.com/nedbat/coveragepy"
source = f"https://files.pythonhosted.org/packages/source/c/coverage/coverage-{pkgver}.tar.gz"
sha256 = "077f0964087883176ff6ab9b074694cae29f8c708273b13ca62c183c6ed716cd"


def pre_check(self):
    # required setup, see tox.ini
    self.do("python3", "igor.py", "zip_mods")


def post_install(self):
    # remove versioned scripts (keep only /usr/bin/coverage)
    self.uninstall("usr/bin/coverage3")
    self.uninstall(f"usr/bin/coverage-{self.python_version}")
