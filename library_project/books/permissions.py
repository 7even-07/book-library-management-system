from django.http import HttpResponseForbidden

def role_required(allowed_roles=[]):
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):
            if request.user.groups.exists():
                role = request.user.groups.first().name
                if role in allowed_roles:
                    return view_func(request, *args, **kwargs)
            return HttpResponseForbidden("Acess Denied")
        return wrapper
    return decorator