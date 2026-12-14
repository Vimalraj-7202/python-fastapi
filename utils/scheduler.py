from apscheduler.schedulers.asyncio import AsyncIOScheduler
scheduler = AsyncIOScheduler()


def sample_job():
    print("Scheduler is running...")
def start_scheduler():
    scheduler.add_job(
        sample_job,trigger="cron",hour=11,minute=52
    )
    scheduler.start()
