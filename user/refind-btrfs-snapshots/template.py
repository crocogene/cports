pkgname = "refind-btrfs-snapshots"
pkgver = "0.2.1"
pkgrel = 0
build_style = "go"
make_build_args = [
    f"-ldflags=-X github.com/jmylchreest/refind-btrfs-snapshots/internal/version.Version={pkgver}",
    "./cmd/...",
]
hostmakedepends = ["go"]
makedepends = ["dinit-chimera"]
depends = ["btrfs-progs"]
pkgdesc = "Generate rEFInd boot menu entries for btrfs snapshots"
license = "GPL-3.0-only"
url = "https://github.com/jmylchreest/refind-btrfs-snapshots"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "88d8a81ead84d556b77ce648b13c92ca98a685a27b09a618818428285e91f156"
# builds completions with host binary
options = ["!cross"]


def post_build(self):
    # cobra generates shell completions; kernel-spy is not cobra-based
    for bin in (
        "refind-btrfs-snapshots",
        "bls-btrfs-snapshots",
        "uki-btrfs-snapshots",
        "peseal",
    ):
        for shell in ["bash", "fish", "zsh"]:
            with open(self.cwd / f"{bin}.{shell}", "w") as comp_file:
                self.do(
                    f"build/{bin}",
                    "completion",
                    shell,
                    stdout=comp_file,
                )


def post_install(self):
    # GPL-3.0-only ships in base-files; installing it is rejected by lint
    self.install_man("docs/man/*.1", glob=True)
    for cfg in (
        "refind-btrfs-snapshots",
        "bls-btrfs-snapshots",
        "uki-btrfs-snapshots",
        "peseal",
    ):
        self.install_file(
            f"configs/{cfg}.yaml", "usr/share/examples/refind-btrfs-snapshots"
        )
    for shell in ["bash", "fish", "zsh"]:
        for f in sorted(self.cwd.glob(f"*.{shell}")):
            self.install_completion(f.name, shell, name=f.stem)
    # the dinit service is auto-split into a -dinit subpackage
    self.install_service(self.files_path / "refind-btrfs-snapshots")


@split("systemd-boot")
def _(self):
    self.subdesc = "systemd-boot BLS/UKI tools"
    self.depends = ["btrfs-progs"]
    self.install_if = [self.parent, "systemd-boot"]

    return [
        "cmd:bls-btrfs-snapshots",
        "cmd:uki-btrfs-snapshots",
        "cmd:peseal",
        "usr/share/examples/refind-btrfs-snapshots/bls-btrfs-snapshots.yaml",
        "usr/share/examples/refind-btrfs-snapshots/uki-btrfs-snapshots.yaml",
        "usr/share/examples/refind-btrfs-snapshots/peseal.yaml",
    ]


@split("debug")
def _(self):
    self.subdesc = "diagnostics"

    return ["cmd:kernel-spy"]
