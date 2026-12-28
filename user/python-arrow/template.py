pkgname = "python-arrow"
pkgver = "1.2.3"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = [
    "python-dateutil",
]
checkdepends = [
    "python-dateutil",
    "python-pytest",
    "python-pytest-cov",
    "python-pytest-mock",
    "python-pytz",
    "python-simplejson",
]
pkgdesc = "Better dates and times for Python"
license = "Apache-2.0"
url = "https://github.com/arrow-py/arrow"
source = f"https://files.pythonhosted.org/packages/source/a/arrow/arrow-{pkgver}.tar.gz"
sha256 = "3934b30ca1b9f292376d9db15b19446088d12ec58629bc3f0da28fd55fb633a1"
