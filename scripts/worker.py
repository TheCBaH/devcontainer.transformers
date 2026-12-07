import os
import sys

# Kernel choice must not depend on the host CPU: scalar ATen loops, one fixed OpenBLAS kernel, no oneDNN/ACL.
PINS = {'PYTHONHASHSEED': '0', 'ATEN_CPU_CAPABILITY': 'default', 'OPENBLAS_CORETYPE': 'ARMV8',
        'OPENBLAS_NUM_THREADS': '1', 'OMP_NUM_THREADS': '1'}


if __name__ == '__main__':
    if any(os.environ.get(key) != value for key, value in PINS.items()):
        os.execve(sys.executable, [sys.executable, *sys.argv], {**os.environ, **PINS})
    import torch
    from torch.nn.attention import SDPBackend, sdpa_kernel
    torch.backends.mkldnn.enabled = False
    sdpa_kernel(SDPBackend.MATH).__enter__()
    from hf_pt2_tools.cli import main
    main()
