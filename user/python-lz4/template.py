pkgname = "python-lz4"
pkgver = "4.4.5"
pkgrel = 0
build_style = "python_pep517"
# Module lz4.stream is experimental and not built by default
make_check_args = [
    "--ignore=tests/stream",
]
hostmakedepends = [
    "pkgconf",
    "python-build",
    "python-installer",
    "python-pkgconfig",
    "python-setuptools_scm",
    "python-wheel",
]
makedepends = [
    "lz4-devel",
    "python-devel",
]
checkdepends = [
    "python-psutil",
    "python-pytest",
]
pkgdesc = "LZ4 bindings for Python"
license = "BSD-3-Clause"
url = "https://github.com/python-lz4/python-lz4"
source = (
    f"https://files.pythonhosted.org/packages/source/l/lz4/lz4-{pkgver}.tar.gz"
)
sha256 = "5f0b9e53c1e82e88c10d7c180069363980136b9d7a8306c4dca4f760d60c39f0"


def pre_check(self):
    # The python_pep517 build style builds the wheel but does not compile
    # C extensions in-place. pytest runs in the source tree and will fail
    # to import compiled modules like lz4._version unless they are built.
    # Running setup.py also triggers setuptools_scm to generate version.py.
    self.do("python3", "setup.py", "build_ext", "--inplace")


def post_install(self):
    self.install_license("LICENSE")
