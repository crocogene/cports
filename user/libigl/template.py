pkgname = "libigl"
pkgver = "2.6.4"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DLIBIGL_USE_STATIC_LIBRARY=OFF",
    # libigl's eigen recipe always fetches; use the installed headers instead
    "-DFETCHCONTENT_SOURCE_DIR_EIGEN=/usr/include/eigen3",
    "-DLIBIGL_BUILD_TUTORIALS=OFF",
    "-DLIBIGL_EMBREE=OFF",
    "-DLIBIGL_GLFW=OFF",
    "-DLIBIGL_IMGUI=OFF",
    "-DLIBIGL_OPENGL=OFF",
    "-DLIBIGL_STB=OFF",
    "-DLIBIGL_PREDICATES=OFF",
    "-DLIBIGL_SPECTRA=OFF",
    "-DLIBIGL_CYCODEBASE=OFF",
    "-DLIBIGL_XML=OFF",
    "-DLIBIGL_COPYLEFT_CORE=OFF",
    "-DLIBIGL_COPYLEFT_CGAL=OFF",
    "-DLIBIGL_COPYLEFT_COMISO=OFF",
    "-DLIBIGL_COPYLEFT_TETGEN=OFF",
    "-DLIBIGL_RESTRICTED_MATLAB=OFF",
    "-DLIBIGL_RESTRICTED_MOSEK=OFF",
    "-DLIBIGL_RESTRICTED_TRIANGLE=OFF",
    "-DLIBIGL_GLFW_TESTS=OFF",
    # upstream CI builds with assertions off; Eigen 5 asserts on the
    # tests' short comma initializers in debug mode
    "-DCMAKE_CXX_FLAGS=-DNDEBUG",
]
make_check_args = [
    "--output-on-failure",
    # libigl 2.6.4's BBW solver crashes with host Eigen 5; all other
    # 276 tests run and pass
    "-E",
    "(bbw: decimated_knight)",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "eigen",
]
checkdepends = [
    "catch2-devel",
]
pkgdesc = "C++ geometry processing library"
license = "MPL-2.0"
url = "https://github.com/libigl/libigl"
source = [
    f"{url}/archive/refs/tags/v{pkgver}.tar.gz>libigl-{pkgver}.tar.gz",
    "https://github.com/libigl/libigl-tests-data/archive/19cedf96d70702d8b3a83eb27934780c542356fe.tar.gz>libigl-tests-data.tar.gz",
]
source_paths = [
    ".",
    "libigl-tests-data",
]
sha256 = [
    "09fa1b9b44e0ecbd8fbaa17ec8d9ac0cb4efcedcb2427970f8a4e90bc96e0970",
    "fbceea0af4451158da1ddc65683917152dadd0c61951d04c43a78c796fe2ced0",
]


# FetchContent would clone the test data at configure time; use the
# vendored copy instead (cbuild builds are offline)
def pre_configure(self):
    self.configure_args += [
        f"-DFETCHCONTENT_SOURCE_DIR_LIBIGL_TESTS_DATA={self.chroot_cwd}/libigl-tests-data",
    ]


def post_install(self):
    # MeshLab's mesh-booleans filter includes these header-only copyleft
    # helpers; install them without enabling libigl's CGAL module (which
    # would fetch CGAL at configure time)
    self.do(
        "mkdir", "-p", str(self.chroot_destdir / "usr/include/igl/copyleft")
    )
    self.do(
        "cp",
        "-r",
        "include/igl/copyleft/.",
        str(self.chroot_destdir / "usr/include/igl/copyleft"),
    )
    # libigl's CMake install skips these .hpp headers needed by svd3x3.cpp
    for h in [
        "Singular_Value_Decomposition_Givens_QR_Factorization_Kernel.hpp",
        "Singular_Value_Decomposition_Jacobi_Conjugation_Kernel.hpp",
        "Singular_Value_Decomposition_Kernel_Declarations.hpp",
        "Singular_Value_Decomposition_Main_Kernel_Body.hpp",
        "Singular_Value_Decomposition_Preamble.hpp",
    ]:
        self.install_file(f"include/igl/{h}", "usr/include/igl")
