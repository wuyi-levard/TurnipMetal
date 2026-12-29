# SPDX-License-Identifier: BSD-2-Clause-Patent
"""The three tests of speed by themselves, and where the compiler is every two seconds."""
import os, subprocess, sys, threading, unittest

import test_builtins, test_memory, test_stages

done = threading.Event()


def sample():
    n = 0
    while not done.wait(2):
        with open('/tmp/bt.txt', 'w') as out:                  # not a pipe: nobody reads one while gdb holds this process
            subprocess.run(['sudo', 'gdb', '-p', str(os.getpid()), '-batch', '-ex', 'thread apply all bt 16'], stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.DEVNULL)
        text = open('/tmp/bt.txt').read()
        names = [line.split(' in ', 1)[-1].split(' (')[0] if ' in ' in line else line.split(None, 1)[-1].split(' (')[0] for line in text.splitlines() if line.startswith('#')]
        kept = [x for x in names if any(k in x for k in ('nir', 'ir3', 'tu_', 'compiler::', 'llvm::'))]
        print('AT', n, ' < '.join(kept[:9]), flush=True)
        n += 1


names = ['test_memory.Addresses', 'test_builtins.Builtins.test_loops_that_hand_values_round_compile_as_fast_as_others', 'test_stages.Branches']
threading.Thread(target=sample, daemon=True).start()
result = unittest.TextTestRunner(verbosity=2, durations=0).run(unittest.defaultTestLoader.loadTestsFromNames(names))
done.set()
sys.exit(not result.wasSuccessful())
