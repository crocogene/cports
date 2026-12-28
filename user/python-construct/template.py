pkgname = "python-construct"
pkgver = "2.10.70"
pkgrel = 0
build_style = "python_pep517"
# Deselect tests requiring the un-packaged 'cloudpickle' dependency
make_check_args = [
    "--deselect",
    "tests/test_core.py::test_pickling_constructs",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
checkdepends = [
    "python-arrow",
    "python-cryptography",
    "python-lz4",
    "python-numpy",
    "python-pytest",
    "python-pytest-benchmark",
    "python-ruamel.yaml",
]
pkgdesc = "Declarative symmetric parser/builder for binary data"
license = "MIT"
url = "https://construct.readthedocs.io"
source = (
    f"https://github.com/construct/construct/archive/refs/tags/v{pkgver}.tar.gz"
)
sha256 = "ea468f7970fe425e2190016875a1f5955d45753d4560e84c5921e8d575b237c2"


def post_install(self):
    self.install_license("LICENSE")
