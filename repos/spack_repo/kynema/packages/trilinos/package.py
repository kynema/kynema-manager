# Copyright (c) 2022, National Technology & Engineering Solutions of Sandia,
# LLC (NTESS). Under the terms of Contract DE-NA0003525 with NTESS, the U.S.
# Government retains certain rights in this software.
#
# This software is released under the BSD 3-clause license. See LICENSE file
# for more details.

from spack.package import *
from spack_repo.builtin.packages.trilinos.package import Trilinos as bTrilinos
from spack_repo.kynema.packages.ctest_package.package import *
find_machine = importlib.import_module("find-kynema-manager")

class Trilinos(bTrilinos):
    url = "https://github.com/trilinos/Trilinos/archive/refs/tags/16.2.0.tar.gz"
    variant("asan", default=False, description="Turn on address sanitizer")
    variant("pic", default=True, description="Position independent code")

    patch("17-1-1-muelu-template.patch", when="@=17.1.1")
    patch("17-1-1-ifpack2-random-shuffle.patch", when="@=17.1.1")
    patch("17-2-1-stk-out-of-bounds-read.patch", when="@17.2")

    depends_on("cgns~shared+static", when="~shared+exodus+cuda")

    def flag_handler(self, name, flags):
        super().flag_handler(name, flags)
        if name == "cxxflags" or name == "cflags":
            if "+stk" in self.spec:
                flags.append("-DUSE_STK_SIMD_NONE")
        return (flags, None, None)

    def setup_build_environment(self, env):
        spec = self.spec
        super().setup_build_environment(env)

        if spec.satisfies("+stk"):
            env.append_flags("CXXFLAGS", "-DUSE_STK_SIMD_NONE")
        if spec.satisfies("+asan"):
            env.append_flags("CXXFLAGS", "-fsanitize=address -fno-omit-frame-pointer")
            env.set("LSAN_OPTIONS", "suppressions={0}".format(join_path(self.package_dir, "sup.asan")))

    def cmake_args(self):
        spec = self.spec

        cmake_options = super().cmake_args()

        if spec.satisfies("+test"):
            cmake_options.append(self.define("Trilinos_ENABLE_Triutils", False))
            cmake_options.append(self.define("Trilinos_ENABLE_TESTS", False))
            cmake_options.append(self.define("STK_ENABLE_TESTS", False))
            cmake_options.append(self.define("STKUnit_tests_ENABLE_TESTS", False))
        if spec.satisfies("+cuda"):
            machine_name, _ = find_machine.get_current_machine()
            if machine_name == "ellis":
                cmake_options.append(self.define("Tpetra_ASSUME_GPU_AWARE_MPI", False))

        if spec.satisfies("+pic"):
            cmake_options.append(self.define("CMAKE_POSITION_INDEPENDENT_CODE", True))

        return cmake_options
