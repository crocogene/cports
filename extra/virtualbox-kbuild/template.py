pkgname = "virtualbox-kbuild"
pkgver = "3692"
pkgrel = 0
hostmakedepends = [
    "autoconf",
    "automake",
    "byacc",
    "flex",
    "subversion",
    "texinfo",
]
pkgdesc = "Cross-platform build framework used by VirtualBox"
license = "GPL-3.0-only"
url = "https://trac.netlabs.org/kbuild"


def fetch(self):
    # no upstream tarball; export the pinned svn revision
    self.do(
        "svn",
        "export",
        "--force",
        f"-r{pkgver}",
        "https://svn.netlabs.org/repos/kbuild/trunk",
        self.chroot_srcdir,
    )


def extract(self):
    # nothing to extract; the source tree was populated by fetch
    pass


def prepare(self):
    # the export does not carry the svn revision info
    (self.cwd / "SvnInfo.kmk").write_text(f"KBUILD_SVN_REV := {pkgver}\n")


def configure(self):
    # generate the configure scripts and aux files for kmk and sed
    self.do(
        "sh",
        "-c",
        "cd src/kmk && aclocal -I config && autoheader && autoconf"
        " && automake --add-missing",
    )
    self.do(
        "sh",
        "-c",
        "cd src/sed && aclocal -I config && autoheader && autoconf"
        " && automake --add-missing",
    )


# override kBuild's GCC3 tool (gcc/g++ defaults) with the clang-only system
_tool_env = {
    "TOOL_GCC3_CC": "clang",
    "TOOL_GCC3_CXX": "clang++",
    "TOOL_GCC3_AS": "clang",
    "TOOL_GCC3_LD": "clang",
}


def build(self):
    self.do(
        "sh",
        "-c",
        "kBuild/env.sh --full gmake -f bootstrap.gmk AUTORECONF=true",
        env=_tool_env,
    )


def check(self):
    # kBuild's tests are kmk build cases; each builds small programs whose
    # sources assert preprocessor conditions, so a clean kmk run = pass
    _tests = ("inherit-target", "inherit-bld", "inherit-misc")
    _failed = []
    for t in _tests:
        sp = self.do(
            "sh",
            "-c",
            f"kBuild/env.sh kmk -C tests/{t}",
            env=_tool_env,
            check=False,
        )
        if sp.returncode == 0:
            self.log(f"test {t}: passed")
        else:
            _failed.append(t)
            self.log(f"test {t}: failed (rc {sp.returncode})")
    self.log(f"kbuild tests: {len(_tests) - len(_failed)}/{len(_tests)} passed")
    if _failed:
        self.error(f"kbuild tests failed: {', '.join(_failed)}")


def install(self):
    # NIX_INSTALL_DIR is kBuild's unix-prefix install mode (nothing to do
    # with NixOS); its extra KBUILD_* defines recompile objects during
    # install, so the tool override is needed here as well
    self.do(
        "sh",
        "-c",
        f"kBuild/env.sh kmk NIX_INSTALL_DIR=/usr PATH_INS={self.chroot_destdir} install",
        env=_tool_env,
    )
