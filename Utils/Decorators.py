import functools

from Services.LogService import warn, log, divider, err

# TODO: Add definitions for func params

def mainclass(method_name):
    def decorator(cls):
        if not hasattr(cls, method_name):
            raise AttributeError(
                f"Class {cls.__name__} don't have method '{method_name}'"
            )

        instance = None

        class SingletonWrapper:
            def __new__(wrapper_cls, *args, **kwargs):
                nonlocal instance
                if instance is None:
                    instance = cls(*args, **kwargs)
                    target_func = getattr(instance, method_name)
                    try:
                        log("main process started")
                        divider()
                        target_func()
                        divider()
                        log("main process finished successfully")
                    except Exception as e:
                        print(f"Error during auto-call of {method_name}: {e}")

                return instance

            def __getattr__(self, name):
                return getattr(instance, name)

            def __repr__(self):
                return f"<Singleton({cls.__name__})>"

        SingletonWrapper.__name__ = cls.__name__
        SingletonWrapper.__qualname__ = cls.__qualname__

        return SingletonWrapper

    return decorator


def safe(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e1:
            try:
                if args:
                    l = lambda: func(args[0])
                else:
                    l = lambda: func()
                return l()
            except Exception as e2:
                err(f"Error in {func.__name__}: {e1}, {e2}")
                return None

    return wrapper
