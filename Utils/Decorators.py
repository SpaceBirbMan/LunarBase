import functools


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
                        target_func()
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
        except Exception as e:
            print(f"Error in {func.__name__}: {e}")
            return None

    return wrapper