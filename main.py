import datetime
import os
import subprocess


def make_commits(start_date: datetime.date, end_date: datetime.date, commits_per_day: int = 1):
    current = start_date
    while current <= end_date:
        date_str = f"{current.isoformat()}T12:00:00"
        env = os.environ.copy()
        env["GIT_AUTHOR_DATE"] = date_str
        env["GIT_COMMITTER_DATE"] = date_str

        for i in range(1, commits_per_day + 1):
            with open("data.txt", "a", encoding="utf-8") as file:
                file.write(f"{current.isoformat()} (#{i}) <- this was the commit for the day!!\n")
            subprocess.run(["git", "add", "data.txt"], check=True)
            subprocess.run(
                ["git", "commit", "-m", f"Commit #{i} for {current.isoformat()}"],
                env=env,
                check=True,
            )

        current += datetime.timedelta(days=1)


if __name__ == "__main__":
    make_commits(datetime.date(2026, 12, 1), datetime.date(2026, 12, 31), commits_per_day=15)
    subprocess.run(["git", "push"], check=True)

