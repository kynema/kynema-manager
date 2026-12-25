# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCgnsutilities(PythonPackage):
    """CGNS utilities for the MDO Lab."""

    homepage = "https://github.com/mdolab/cgnsutilities"
    git = "https://github.com/mdolab/cgnsutilities.git"

    maintainers("mdolab")

    version("main", branch="main")
    version("2.9.0", tag="v2.9.0")
    version("2.8.1", tag="v2.8.5")
    version("2.8.0", tag="v2.8.4")
    version("2.7.1", tag="v2.7.0")
    version("2.7.0", tag="v2.6.2")

    depends_on("python@3.11:", type=("build", "run"))
    depends_on("py-pip", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("py-wheel", type="build")

    depends_on("py-numpy@1.25:", type=("build", "run"))
    depends_on("py-scipy@1.11:", type=("build", "run"))
    depends_on("py-packaging", type=("build", "run"))

    depends_on("cgns@4.5.0+fortran~hdf5~int64~scoping")

    depends_on("gmake", type="build")
    depends_on("fortran", type="build")
    depends_on("c", type="build")

    @run_before("install")
    def build_fortran_ext(self):
        copy("config/defaults/config.LINUX_GFORTRAN.mk", "config/config.mk")
        # Update CGNS_INCLUDE_FLAGS and CGNS_LINKER_FLAGS in config/config.mk
        # to point to self.spec["cgns"].prefix if needed
        make()

    def setup_build_environment(self, env):
        # Point the build at the Spack-provided CGNS and PETSc installs.
        env.set("CGNS_HOME", self.spec["cgns"].prefix)
        env.set("FC", spack_fc)
        env.set("CC", spack_cc)
        env.set("F2PY", self.spec["py-numpy"].prefix + "/bin/f2py")
