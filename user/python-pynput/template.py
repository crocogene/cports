pkgname = "python-pynput"
pkgver = "1.8.2"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-six",
]
depends = [
    "python-evdev",
    "python-six",
    "python-xlib",
]
pkgdesc = "Monitor and control keyboard and mouse input"
license = "LGPL-3.0-or-later"
url = "https://github.com/moses-palmer/pynput"
source = f"$(PYPI_SITE)/p/pynput/pynput-{pkgver}.tar.gz"
sha256 = "f493c87157cd3861b4468f7f896857051762f44ed26f1b641e7cc5840a457087"
# the suites want a display server and real input devices
options = ["!check"]


def post_patch(self):
    # setup_requires pins release-only helpers (setuptools-lint, sphinx,
    # twine) that the wheel build never uses
    (self.cwd / "setup.py").write_text(
        (self.cwd / "setup.py")
        .read_text()
        .replace(
            "setup_requires=RUNTIME_PACKAGES + SETUP_PACKAGES",
            "setup_requires=RUNTIME_PACKAGES",
        )
    )
