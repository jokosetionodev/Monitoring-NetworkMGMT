from apscheduler.schedulers.background import BackgroundScheduler
from app.extensions import db
from app.models.target import Target
from app.models.log import Log
from app.services.checker import check_website
from app.services.notifier import notify
from datetime import datetime

scheduler = BackgroundScheduler({
    'apscheduler.job_defaults.max_instances': 1,
    'apscheduler.job_defaults.coalesce': True
})

def monitor_targets(app):
    print("🔥 Scheduler jalan...")

    with app.app_context():
        targets = Target.query.all()

        for target in targets:
            try:
                print(f"Checking: {target.url}")

                current_status = check_website(target.url)

                print("DB SEBELUM:", target.status)
                print("HASIL BARU:", current_status)

                # 🔔 notif hanya jika berubah
                if current_status != target.status:
                    print("🚨 STATUS BERUBAH!")
                    msg = f"{target.name} {'UP ✅' if current_status else 'DOWN ❌'}"

                    try:
                        notify(msg)
                    except Exception as e:
                        print("NOTIFY ERROR:", e)

                # ✅ update DB
                target.status = current_status
                target.last_checked = datetime.utcnow()
                db.session.add(target)

                # 📝 log history
                log = Log(target_id=target.id, status=current_status)
                db.session.add(log)

            except Exception as e:
                print("ERROR TARGET:", e)

        db.session.commit()


def start_scheduler(app):
    scheduler.add_job(
        lambda: monitor_targets(app),
        trigger='interval',
        seconds=300
    )

    scheduler.start()