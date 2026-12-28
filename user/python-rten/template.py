pkgname = "python-rten"
# Upstream's PyPI prerelease "0.29.0a1"; apk-tools suffixes spell out in full
# ("_alpha1", not "_a1") and sort below the future 0.29.0 release.
pkgver = "0.29.0_alpha1"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "cargo",
    "python-build",
    "python-installer",
    "python-maturin",
]
makedepends = ["rust-std"]
depends = ["python", "python-numpy"]
pkgdesc = "Python bindings for RTen, the pure-Rust ONNX model runtime"
license = "MIT OR Apache-2.0"
url = "https://github.com/robertknight/rten"
# The PyPI sdist (not the git tag): 0.29.0a1 is unreleased as a tag but is
# the version the myna server's uv.lock pins, and it carries the whole
# workspace with the rten-py crate and its Cargo.lock for vendoring.
source = "$(PYPI_SITE)/r/rten/rten-0.29.0a1.tar.gz"
sha256 = "cfa40601dabc95e4bd56cef5f2290b8acd2d86075c56454957d50adfc9649544"
# The binding's own tests synthesize ONNX graphs with the onnx package,
# which chimera does not package yet, so there is nothing to run here.
options = ["!check"]


def post_patch(self):
    from cbuild.util import cargo

    # Chimera's python-maturin is 1.15; the sdist asks for >=1.16, but the
    # [tool.maturin] options rten-py uses (module-name, python-source,
    # manifest-path, profile, features) all predate 1.16, so the pin is
    # relaxed rather than bumping the shared maturin port.
    pyproject = self.cwd / "pyproject.toml"
    pyproject.write_text(
        pyproject.read_text().replace(
            'requires = ["maturin>=1.16,<2.0"]', 'requires = ["maturin"]'
        )
    )

    cargo.Cargo(self).vendor()


def post_install(self):
    self.install_license("LICENSE-MIT.txt")
    self.install_license("LICENSE-APACHE.txt")
