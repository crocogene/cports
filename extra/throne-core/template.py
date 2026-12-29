pkgname = "throne-core"
pkgver = "1.5.0"
pkgrel = 0
build_style = "go"
make_env = {"CGO_ENABLED": "0"}
# {singbox_version} is resolved in prepare via `go list -m`, as upstream's go_core.sh does
make_build_args = [
    "-ldflags=-checklinkname=0 -X github.com/sagernet/sing-box/constant.Version={singbox_version} -X runtime.godebugDefault=multipathtcp=0,tlsdemote256ecc=0,x509sslcertoverrideplatform=0",
]
hostmakedepends = ["go", "protobuf-protoc"]
go_build_tags = [
    "badlinkname",
    "tfogo_checklinkname0",
    "with_clash_api",
    "with_dhcp",
    "with_gvisor",
    "with_ikev2",
    "with_naive_outbound",
    "with_netbird",
    "with_openvpn",
    "with_openconnect",
    "with_purego",
    "with_quic",
    "with_sstp",
    "with_tailscale",
    "with_utls",
    "with_wireguard",
]
install_if = [self.with_pkgver("throne")]
pkgdesc = "Throne proxy core"
license = "GPL-3.0-only"
url = "https://github.com/throneproj/Throne"
source = (
    f"https://github.com/throneproj/Throne/archive/refs/tags/{pkgver}.tar.gz"
)
sha256 = "2375876db7230c00ec0638a32fd84662d26b4bc90e422fccbbe1115cf493ab87"
# tests need network
options = ["!check"]


def extract(self):
    self.do(
        "tar",
        "-xzf",
        f"{self.chroot_sources_path}/{pkgver}.tar.gz",
        "-C",
        self.chroot_srcdir,
        "--strip-components=2",
        f"Throne-{pkgver}/core",
    )


def prepare(self):
    from cbuild.util import golang

    self.golang.mod_download()
    # additionaly download protoc-gen-go-grpc
    self.do(
        "go",
        "get",
        "-tool",
        "google.golang.org/grpc/cmd/protoc-gen-go-grpc@v1.6.2",
        env=golang.get_go_env(self),
        allow_network=True,
    )
    # stamp the sing-box version into the core
    singbox_version_out = self.do(
        "go",
        "list",
        "-m",
        "-f",
        "{{.Version}}",
        "github.com/sagernet/sing-box",
        env=golang.get_go_env(self),
        capture_output=True,
    )
    self.make_build_args[0] = self.make_build_args[0].replace(
        "{singbox_version}", singbox_version_out.stdout.strip().decode()
    )


def pre_build(self):
    # generate protoc go utilities (not packaged in chimera-linux)
    self.mkdir("bin")
    self.golang.build(
        args=[
            "-o",
            "bin/protoc-gen-go",
            "google.golang.org/protobuf/cmd/protoc-gen-go",
        ],
    )
    self.golang.build(
        args=[
            "-o",
            "bin/protoc-gen-go-grpc",
            "google.golang.org/grpc/cmd/protoc-gen-go-grpc",
        ],
    )
    # generate protoc definitions
    self.do(
        "protoc",
        "--go_out=gen",
        "--go-grpc_out=gen",
        "gen/libcore.proto",
        env={"PATH": f"/usr/bin:{self.chroot_cwd}/bin"},
    )


def install(self):
    self.install_bin("build/ThroneCore")
