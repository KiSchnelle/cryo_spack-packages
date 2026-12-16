# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.packages.rust.package import Rust as BuiltinRust

from spack.package import *


class Rust(BuiltinRust):
    """The Rust programming language toolchain, with 1.100.1."""

    # Rust 1.100.1, the newest stable; builtin stops at 1.97.1. Rust is built with the binary
    # compiler of the previous version, 1.99, which the rust-bootstrap override adds. With
    # 1.100 itself as bootstrap compiler, the build stops on a lint warning in rustc-main.
    # Remove this override once builtin has 1.100.1.
    version("1.100.1", sha256="0478d9d8c0e462dfc51bc277c77dab80de8f93d83a39ad8f258bf92e6678a5ad")

    depends_on("rust-bootstrap@1.99", type="build", when="@1.100")
