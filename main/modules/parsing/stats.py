def report():
    values = {}
    with open("/proc/self/status", encoding="utf-8") as f:
        for line in f:
            key, _, rest = line.partition(":")
            if key in ("VmRSS", "RssAnon", "RssFile", "RssShmem", "Threads"):
                values[key] = int(rest.split()[0])

    def mb(key):
        return values.get(key, 0) / 1024

    return (f"RSS {mb('VmRSS'):.0f} MB = own memory {mb('RssAnon'):.0f} MB "
            f"+ shared libs {mb('RssFile'):.0f} MB (+ shm {mb('RssShmem'):.0f} MB), "
            f"threads: {values.get('Threads', 0)}")
