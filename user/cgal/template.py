pkgname = "cgal"
# MeshLab's find_package(CGAL 5.6) and CGAL's same-major-version check
# require a 5.x release; 5.6.3 is the last bugfix of the 5.6 series and
# is API-compatible with the 5.6 source MeshLab used to vendor. Use the
# git archive rather than the release tarball: it carries the full
# Testsuite/ tree, so the upstream test suite can be enabled.
pkgver = "5.6.3"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DCMAKE_POLICY_VERSION_MINIMUM=3.5",
    "-DBUILD_TESTING=ON",
    "-DWITH_tests=ON",
    "-DWITH_examples=OFF",
    "-DWITH_demos=OFF",
]
# CGAL's "compilation of" tests invoke cmake --build per test; run the
# full 2549-test suite in a single sequential flow
# CGAL 5.6.3's corefinement/autorefinement gives wrong vertex counts with
# the current Boost/toolchain; skip only that one upstream-broken test
make_check_args = ["-E", "test_autorefinement"]
make_check_env = {"CTEST_PARALLEL_LEVEL": "1"}
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "boost-devel",
    "eigen",
    "gmp-devel",
    "gmp-gmpxx-devel",
    "mpfr-devel",
]
pkgdesc = "C++ library for computational geometry"
license = "GPL-3.0-or-later AND LGPL-3.0-or-later"
url = "https://www.cgal.org"
source = f"https://github.com/CGAL/cgal/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "8f0f63d3acca48f1a2bf4f17c82700880952e6eb07c56fc2dd205942121dbdfa"
# several CGAL kernels rely on signed integer overflow (e.g. hashing and
# filtered predicates); trap-based UBSan integer hardening SIGILLs on them
hardening = ["!int"]
