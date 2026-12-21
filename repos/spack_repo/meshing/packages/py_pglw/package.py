# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPglw(PythonPackage):
    """PGLW: Python package from DTU Wind Energy (frza GitLab group)."""

    homepage = "https://gitlab.windenergy.dtu.dk/frza/PGL"
    git = "https://gitlab.windenergy.dtu.dk/frza/PGL.git"

    # NOTE: no release tags/checksums were available when this was written,
    # so the package tracks the main branch (same approach as py-pyhyp).
    # Pin a real tag or commit once a release is chosen.
    version("master", branch="master")
    version("1.3.3", tag="1.3.3")
    version("1.3.2", tag="1.3.2")
    version("1.3.1", tag="1.3.1")
    version("1.3.0", tag="1.3.0")
    version("1.2.0", tag="1.2.0")
    version("1.1.0", tag="1.1.0")


    # --- Build system ---
    depends_on("py-setuptools@61:", type="build")
    depends_on("py-setuptools-scm@8.0:", type="build")

    # --- Python runtime dependencies ---
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-scipy", type=("build", "run"))
    depends_on("py-black", type=("build", "run"))     # black==24.8.0
    depends_on("py-isort", type=("build", "run"))      # isort==5.6.4
    depends_on("py-flake8", type=("build", "run"))     # flake8==5.0.4
    depends_on("py-ruamel-yaml", type=("build", "run"))
