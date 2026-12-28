pkgname = "python-hatch-fancy-pypi-readme"
pkgver = "25.1.0"
pkgrel = 0
build_style = "python_pep517"
make_check_args = ["-m", "not slow"]
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
]
depends = [
    "python-hatchling",
]
checkdepends = [
    "python-pytest",
    "python-wheel",
]
pkgdesc = "Fancy PyPI READMEs with Hatch"
license = "MIT"
url = "https://github.com/hynek/hatch-fancy-pypi-readme"
source = f"https://files.pythonhosted.org/packages/source/h/hatch-fancy-pypi-readme/hatch_fancy_pypi_readme-{pkgver}.tar.gz"
sha256 = "9c58ed3dff90d51f43414ce37009ad1d5b0f08ffc9fc216998a06380f01c0045"


def post_install(self):
    self.install_license("LICENSE.txt")
