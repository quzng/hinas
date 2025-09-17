from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):
    print(f"Exception occurred: {exc}")
    print(f"Context: {context}")
    response = exception_handler(exc, context)
    return response
