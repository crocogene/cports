pkgname = "safeint"
pkgver = "3.0.28a"
pkgrel = 0
pkgdesc = "Safe arithmetic library for C++, guarding against integer overflow"
license = "MIT"
url = "https://github.com/dcleblanc/SafeInt"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "9e652d065a3cef80623287d5dc61edcf6a95ddab38a9dfeb34f155261fc9cef7"
# header-only library, nothing to run
options = ["!check"]


def install(self):
    self.install_file("SafeInt.hpp", "usr/include")
    self.install_license("LICENSE")
