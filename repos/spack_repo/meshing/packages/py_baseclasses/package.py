# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBaseclasses(PythonPackage):
    """Base classes used by MDO Lab tools."""

    homepage = "https://github.com/mdolab/baseclasses"
    git = "https://github.com/mdolab/baseclasses.git"

    maintainers("mdolab")

    version("main", branch="main")
    version("1.9.0", tag="v1.9.0")
    version("1.8.5", tag="v1.8.5")
    version("1.8.4", tag="v1.8.4")
    version("1.8.3", tag="v1.8.3")
    version("1.8.2", tag="v1.8.2")
    version("1.8.1", tag="v1.8.1")
    version("1.8.0", tag="v1.8.0")
    version("1.7.0", tag="v1.7.0")
    version("1.6.2", tag="v1.6.2")

    depends_on("python@3.11:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-wheel", type="build")

    depends_on("py-numpy@1.25:", type=("build", "run"))
    depends_on("py-packaging", type=("build", "run"))
