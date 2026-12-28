pkgname = "python-pytest-cov"
pkgver = "7.1.0"
pkgrel = 0
build_style = "python_pep517"
# Deselect test of 'celery', which is not available in chimera-linux
make_check_args = [
    "--deselect",
    "tests/test_pytest_cov.py::test_celery",
]
hostmakedepends = [
    "python-build",
    "python-hatch-fancy-pypi-readme",
    "python-hatchling",
    "python-installer",
]
depends = [
    "python-coverage",
    "python-pluggy",
    "python-pytest",
]
checkdepends = [
    "python-coverage",
    "python-process-tests",
    "python-pytest-xdist",
]
pkgdesc = "Pytest plugin for measuring coverage"
license = "MIT"
url = "https://pytest-cov.readthedocs.io/en/latest"
source = f"https://files.pythonhosted.org/packages/source/p/pytest-cov/pytest_cov-{pkgver}.tar.gz"
sha256 = "30674f2b5f6351aa09702a9c8c364f6a01c27aae0c1366ae8016160d1efc56b2"


def post_install(self):
    self.install_license("LICENSE")
