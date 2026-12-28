pkgname = "python-ml_dtypes"
pkgver = "0.7.0"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "cmake",
    "ninja",
    "python-build",
    "python-installer",
    "python-scikit_build_core",
]
makedepends = [
    "python-devel",
    "python-numpy-devel",
]
depends = [
    "python",
    "python-numpy",
]
checkdepends = [*depends]
pkgdesc = "NumPy dtype extensions for machine learning"
license = "Apache-2.0 AND MPL-2.0"
url = "https://github.com/jax-ml/ml_dtypes"
source = f"$(PYPI_SITE)/m/ml-dtypes/ml_dtypes-{pkgver}.tar.gz"
sha256 = "67fd890fb09d1e068cfe1b4dc8e204430ae7632102b4a4f854b093b6f02b3950"
# python_pep517 doesn't pass a CMake toolchain to scikit-build-core
options = ["!cross"]


def check(self):
    from cbuild.util import python

    envpy = python.setup_wheel_venv(self, ".cbuild-checkenv")

    self.do(
        envpy,
        "-c",
        """\
import numpy as np
import ml_dtypes

a = np.array([1.0, -2.5, 3.75], dtype=ml_dtypes.bfloat16)
assert np.array_equal((a + a).astype(np.float32), [2.0, -5.0, 7.5])

b = np.array([0.5, 448.0], dtype=ml_dtypes.float8_e4m3fn)
assert np.array_equal(b.astype(np.float32), [0.5, 448.0])

print("ml_dtypes", ml_dtypes.__version__, "OK")
""",
        # can't run from source directory, the sources would
        # shadow the installed wheel (which has the compiled module)
        wrksrc=f"{self.chroot_cwd}/.cbuild-checkenv",
        path=[envpy.parent],
    )
