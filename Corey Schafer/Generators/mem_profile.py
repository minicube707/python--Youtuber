
import os
import sys

if sys.platform == "win32":
    import psutil
else:
    import resource


def memory_usage_psutil():
    """Return current memory usage in MB."""
    process = psutil.Process(os.getpid())
    mem = process.memory_info().rss / float(2 ** 20)
    return mem


def memory_usage_resource():
    """Return peak memory usage in MB."""
    rusage_denom = 1024.

    if sys.platform == "darwin":
        # macOS returns bytes instead of kilobytes
        rusage_denom = 1024. * 1024.

    mem = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / rusage_denom
    return mem


def memory_usage():
    """Automatically select the appropriate memory profiler."""
    if sys.platform == "win32":
        return memory_usage_psutil()
    else:
        return memory_usage_resource()
