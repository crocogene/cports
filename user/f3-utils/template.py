pkgname = "f3-utils"
pkgver = "10.0"
pkgrel = 0
build_style = "makefile"
make_build_args = ["all", "extra"]
make_install_args = ["install-extra"]
make_use_env = True
makedepends = ["argp-standalone", "parted-devel", "linux-headers", "udev-devel"]
pkgdesc = "Flash devices tester"
license = "GPL-3.0-only"
url = "https://github.com/AltraMayor/f3"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "ce54275b7793f97391583ede33c1d87590901d8da20cce604b1f07a029aefc67"
tool_flags = {
    "LDFLAGS": ["-largp"],
}
# no check target
options = ["!check"]
