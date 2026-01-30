import os
import platform
import socket
import subprocess
import psutil
import cpuinfo
import GPUtil


def get_hostname():
    return socket.gethostname()


def get_system_info():
    system = platform.system()
    kernel = platform.release()
    compiler = subprocess.getoutput("clang --version").split("\n")[0]
    return system, kernel, compiler


def get_cpu_info():
    info = cpuinfo.get_cpu_info()
    cpu_name = info.get('brand_raw', 'Unknown CPU')
    cores = psutil.cpu_count(logical=False)
    return f"{cpu_name} {cores} (Core)"


def get_memory_info():
    mem = psutil.virtual_memory()
    used = round(mem.used / (1024 ** 3))
    total = round(mem.total / (1024 ** 3))
    percent = mem.percent
    return used, total, percent


def get_disk_info():
    disk = psutil.disk_usage("/")
    used = round(disk.used / (1024 ** 3))
    total = round(disk.total / (1024 ** 3))
    percent = disk.percent
    return used, total, percent


def get_gpu_info():
    gpus = GPUtil.getGPUs()
    if not gpus:
        return "No information! Probably the GPU is onboard!"
    else:
        info_list = []
        for gpu in gpus:
            info_list.append(f"{gpu.name} ({gpu.memoryTotal} MB)")
        return "\n".join(info_list)


def main():
    print("———- System Info ———-")
    print(f"Hostname : {get_hostname()}")

    system, kernel, compiler = get_system_info()
    print(f"System : {system}")
    print(f"Kernel : {kernel}")
    print(f"Compiler : {compiler}")

    print(f"CPU : {get_cpu_info()}")

    mem_used, mem_total, mem_percent = get_memory_info()
    disk_used, disk_total, disk_percent = get_disk_info()
    print(f"Memory : {mem_total} GiB")
    print(f"Disk : {disk_total} GiB")

    print("\n———- GPU ———-")
    print(get_gpu_info())

    print("\n———- RAM & Disk usage ———-")
    print(f"RAM Used : {mem_used} GiB / {mem_total} GiB ( {mem_percent} % )")
    print(f"Disk Used : {disk_used} GiB / {disk_total} GiB ( {disk_percent} % )")


if __name__ == "__main__":
    main()
