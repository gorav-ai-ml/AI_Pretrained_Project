
import subprocess
import json


class Battery:

    def get_status(self):

        try:

            command = [
                "powershell",
                "-NoProfile",
                "-Command",
                "Get-CimInstance Win32_Battery | "
                "Select-Object EstimatedChargeRemaining, BatteryStatus | "
                "ConvertTo-Json"
            ]

            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=10
            )

            if result.returncode != 0:
                return "Battery information nahi mil paayi."

            if not result.stdout.strip():
                return "Battery detect nahi hui. Laptop AC power par ho sakta hai."

            data = json.loads(result.stdout)

            if isinstance(data, list):
                data = data[0]

            percentage = data.get("EstimatedChargeRemaining")
            status_code = data.get("BatteryStatus")

            status_names = {
                1: "Discharging",
                2: "Charging",
                3: "Fully Charged",
                4: "Low Battery",
                5: "Critical Battery",
                6: "Charging",
                7: "Charging",
                8: "Charging",
                9: "Charging",
                10: "Partially Charged"
            }

            status = status_names.get(
                status_code,
                "Unknown"
            )

            return (
                f"Battery Level: {percentage}%\n"
                f"Battery Status: {status}"
            )

        except Exception as error:
            return f"Battery Error: {error}"
