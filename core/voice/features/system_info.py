
import platform
import psutil
import os


class SystemInfo:

    def get_system_info(self):

        try:

            system = platform.system()
            version = platform.version()
            processor = platform.processor()
            architecture = platform.architecture()[0]
            ram = psutil.virtual_memory()

            total_ram = round(
                ram.total / (1024 ** 3), 2
            )

            available_ram = round(
                ram.available / (1024 ** 3), 2
            )

            cpu_cores = os.cpu_count()

            return (
                "Laptop System Information\n"
                f"Operating System: {system}\n"
                f"System Version: {version}\n"
                f"Processor: {processor}\n"
                f"Architecture: {architecture}\n"
                f"CPU Cores: {cpu_cores}\n"
                f"Total RAM: {total_ram} GB\n"
                f"Available RAM: {available_ram} GB"
            )

        except Exception as error:

            return f"System Information Error: {error}"
