pkgname = "python-pyaudio"
pkgver = "0.2.14"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
makedepends = ["portaudio-devel", "python-devel"]
pkgdesc = "PortAudio bindings for Python"
license = "MIT"
url = "https://people.csail.mit.edu/hubert/pyaudio"
source = f"$(PYPI_SITE)/P/PyAudio/PyAudio-{pkgver}.tar.gz"
sha256 = "78dfff3879b4994d1f4fc6485646a57755c6ee3c19647a491f790a0895bd2f87"
# the tests want an audio device
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")
