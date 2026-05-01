from app import create_app
from app.scheduler.jobs import start_scheduler
from app.services.telegram import send_telegram

app = create_app()

if __name__ == "__main__":
    with app.app_context():
        send_telegram("TEST NOTIF 🚀")

    start_scheduler(app)
    app.run(debug=False, use_reloader=False)