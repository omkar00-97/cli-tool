import argparse
import subprocess
import logging


logging.basicConfig(
    filename="monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


parser = argparse.ArgumentParser(description="DevOps Monitor")

parser.add_argument(
    "task",
    choices=["memory", "disk", "cpu", "all", "health"]
)

args = parser.parse_args()

scripts = {
    "memory": "/home/omkar/tasks/cli_tool/memory.sh",
    "disk": "/home/omkar/tasks/cli_tool/disk_space.sh",
    "cpu": "/home/omkar/tasks/cli_tool/cpu_info.sh"
}


if args.task == "memory":
    subprocess.run(["bash", "/home/omkar/tasks/cli_tool/memory.sh"], check=True)

elif args.task == "disk":
    subprocess.run(["bash", "/home/omkar/tasks/cli_tool/disk_space.sh"], check=True)

elif args.task == "cpu":
    subprocess.run(["bash", "/home/omkar/tasks/cli_tool/cpu_info.sh"], check=True)

elif args.task == "all":
    subprocess.run(["bash", "/home/omkar/tasks/cli_tool/memory.sh"], check=True)
    subprocess.run(["bash", "/home/omkar/tasks/cli_tool/disk_space.sh"], check=True)
    subprocess.run(["bash", "/home/omkar/tasks/cli_tool/cpu_info.sh"], check=True)


elif args.task == "health":

    cpu = subprocess.check_output(
        "top -bn1 | grep 'Cpu(s)' | awk '{print 100-$8}'",
        shell=True, text=True
    ).strip()

    ram = subprocess.check_output(
        "free | awk '/Mem:/ {print ($3/$2)*100}'",
        shell=True, text=True
    ).strip()

    disk = subprocess.check_output(
        "df -h / | awk 'NR==2 {print $5}'",
        shell=True, text=True
    ).strip().replace("%", "")

    print("===== SERVER HEALTH CHECK =====")

    overall = "HEALTHY"

    for name, usage, limit in [
        ("CPU", float(cpu), 80),
        ("RAM", float(ram), 80),
        ("Disk", float(disk), 80)
    ]:
        status = "HEALTHY" if usage < limit else "WARNING"

        if status == "WARNING":
            overall = "WARNING"
            logging.warning(
		"%s usage is high: %.0f%% (Threshold: %s%%)",
		 name, usage, limit
		)

        print(f"{name} Usage: {usage:.0f}% [{status}]")

    print(f"\nOverall Status: {overall}")


logging.info("DevOps monitoring tool ended")

