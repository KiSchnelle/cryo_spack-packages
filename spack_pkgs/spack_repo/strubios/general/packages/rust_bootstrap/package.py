# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.packages.rust_bootstrap.package import (
    RustBootstrap as BuiltinRustBootstrap,
)

from spack.package import *


class RustBootstrap(BuiltinRustBootstrap):
    """Binary bootstrap Rust compiler, with 1.100.1."""

    # The binary Rust 1.100.1 to build rust@1.100.1 with (see the rust override); builtin stops
    # at 1.96.0. sha256 from the .sha256 files on static.rust-lang.org, Linux only.
    # Remove this override once builtin has 1.99 or 1.100.
    new_releases = {
        "1.100.1": {
            "linux": {
                "x86_64": "cf0d1dc00dbccc0bc63ec0bdb3da8bafe3e969cb3fbfa36dc5e6205467a50fea",
                "aarch64": "480fe52727ce7372f0b2597c24e462bb3f25d1dc534a05c3e003cf7254e69153",
            }
        }
    }
    rust_releases = {**new_releases, **BuiltinRustBootstrap.rust_releases}

    # As builtin does: a version only where its binary exists.
    for _release, _systems in new_releases.items():
        _sha256 = _systems.get(BuiltinRustBootstrap.os, {}).get(BuiltinRustBootstrap.target)
        if _sha256:
            version(_release, sha256=_sha256)
