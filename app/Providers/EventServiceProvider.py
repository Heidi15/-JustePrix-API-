# app/Providers/EventServiceProvider.py
from app.Listeners.LogListener import LogListener


class EventServiceProvider:
    _booted = False

    @classmethod
    def boot(cls) -> None:
        if cls._booted:
            return
        cls._booted = True
        LogListener.register()
