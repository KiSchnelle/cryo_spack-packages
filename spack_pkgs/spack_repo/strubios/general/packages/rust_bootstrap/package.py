# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.packages.rust_bootstrap.package import (
    RustBootstrap as BuiltinRustBootstrap,
)

from spack.package import *


class RustBootstrap(BuiltinRustBootstrap):
    """Binary bootstrap Rust compiler, with 1.99.1."""

    # The binary Rust 1.99.1 to build rust@1.100.1 with (see the rust override); builtin stops
    # at 1.96.0. sha256 from the .sha256 files on static.rust-lang.org, Linux only.
    # Remove this override once builtin has 1.99.
    new_releases = {
        "1.99.1": {
            "linux": {
                "x86_64": "231fcae47ee950621374725b5fc3b5441d2fbda2955ac45dd7dc816d8876cfe7",
                "aarch64": "a48fb1e853be56ce9b8e2751f5464dbd5e16440cd81e237920f3a5e7e806333e",
            }
        }
    }
    rust_releases = {**new_releases, **BuiltinRustBootstrap.rust_releases}

    # As builtin does: a version only where its binary exists.
    for _release, _systems in new_releases.items():
        _sha256 = _systems.get(BuiltinRustBootstrap.os, {}).get(BuiltinRustBootstrap.target)
        if _sha256:
            version(_release, sha256=_sha256)
