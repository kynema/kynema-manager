# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyhyp(PythonPackage):
    """pyHyp: hyperbolic volume mesh generator from the MDO Lab (MACH-Aero)
    tool suite. Uses a Fortran core built against CGNS and PETSc, exposed
    through Python and parallelized with MPI."""

    homepage = "https://github.com/mdolab/pyhyp"
    git = "https://github.com/mdolab/pyhyp.git"

    maintainers("mdolab")

    # NOTE: pin real tags/commits once you pick a release. Branch-based
    # versions are used here because no release checksums are available.
    version("main", branch="main")
    version("2.6.3", tag="v2.6.3")
    version("2.6.2", tag="v2.6.2")
    version("2.6.1", tag="v2.6.1")
    version("2.6.0", tag="v2.6.0")
    version("2.5.0", tag="v2.5.0")
    version("2.4.0", tag="v2.4.0")

    # --- Python toolchain (latest column: Python 3.11.*) ---
    depends_on("python@3.11:3.11", type=("build", "run"))
    depends_on("py-pip", type="build")
    depends_on("py-setuptools@77.0.0:", type="build")
    depends_on("py-wheel@0.44.0:", type="build")

    # --- Python runtime packages (latest column) ---
    depends_on("py-numpy@1.26:1.26", type=("build", "run"))   # NumPy 1.26.*
    depends_on("py-scipy@1.15:1.15", type=("build", "run"))   # SciPy 1.15.*
    depends_on("py-mpi4py@4.0.3", type=("build", "run"))      # mpi4py 3.1.6
    depends_on("py-petsc4py@3.21", type=("build", "run"))     # must match PETSc major.minor
    depends_on("py-tabulate@0.10.0", type=("build", "run"))  # tabulate 0.9.0
    depends_on("py-baseclasses@1.9.0:1.9.0", type=("build", "run"))  # baseclasses 1.9.0
    depends_on("py-cgnsutilities@2.9.0:2.9.0", type=("build", "run"))  # cgnsutilities 2.9.0

    # --- Compiled dependencies (latest column) ---
    depends_on("openmpi@5.0:5.0")                             # OpenMPI 5.0.*
    depends_on("petsc@3.21:3.21+mpi+shared~complex+double+metis+superlu+superlu-dist~debug cxxstd=11")                   # PETSc 3.21.*
    depends_on("cgns@4.5.0+fortran~hdf5~int64~scoping")               # CGNS 4.5.0 (ADF, no HDF5)

    depends_on("gmake", type="build")
    depends_on("fortran", type="build")

    @run_before("install")
    def build_fortran_extension(self):
        # Copy appropriate config.mk and compile hyp.so before pip runs
        copy("config/defaults/config.LINUX_GFORTRAN.mk", "config/config.mk")
        make()

    def setup_build_environment(self, env):
        # Point the build at the Spack-provided CGNS and PETSc installs.
        env.set("CGNS_HOME", self.spec["cgns"].prefix)
        env.set("PETSC_DIR", self.spec["petsc"].prefix)
        env.set("MPICC", self.spec["mpi"].mpicc)
        env.set("MPIF90", self.spec["mpi"].mpifc)
        env.set("FC", spack_fc)
        env.set("F2PY", self.spec["py-numpy"].prefix + "/bin/f2py")

    def setup_run_environment(self, env):
        env.prepend_path("LD_LIBRARY_PATH", self.spec["cgns"].prefix.lib)

    # @run_after("install")
    # def check_import(self):
    #     # Fail the install early if the compiled extension is not importable.
    #     with working_dir("spack-test", create=True):
    #         python("-m","-c", "from pyhyp import pyHyp")
