# SPDX-License-Identifier: BSD-2-Clause-Patent
"""The three tests of speed by themselves, then the whole suite with its slowest tests."""
import subprocess, sys, unittest

import test_builtins, test_memory, test_stages

names = ['test_memory.Addresses.test_out_of_loops_compile_as_fast_as_others', 'test_stages.Branches',
         'test_builtins.Builtins.test_loops_that_hand_values_round_compile_as_fast_as_others']
result = unittest.TextTestRunner(verbosity=2, durations=0).run(unittest.defaultTestLoader.loadTestsFromNames(names))
sys.stdout.flush()
suite = subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests/compiler', '--durations', '15'], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
print('SUITE', *suite.stderr[suite.stderr.find('Slowest test durations'):].splitlines(), sep='\n')
sys.exit(not result.wasSuccessful() or suite.returncode)
