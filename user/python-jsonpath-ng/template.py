pkgname = "python-jsonpath-ng"
pkgver = "1.7.0"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = [
    "python-ply",
]
checkdepends = [
    "python-pytest",
    *depends,
]
pkgdesc = "Implementation of JSONPath for Python"
license = "Apache-2.0"
url = "https://github.com/h2non/jsonpath-ng"
source = f"https://files.pythonhosted.org/packages/source/j/jsonpath-ng/jsonpath-ng-{pkgver}.tar.gz"
sha256 = "f6f5f7fd4e5ff79c785f1573b394043b39849fb2bb47bcead935d12b00beab3c"
