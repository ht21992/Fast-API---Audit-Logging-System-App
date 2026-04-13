def get_user_id_from_request(request):
    # Plug the auth logic here
    auth = request.headers.get("authorization")

    if not auth:
        return None

    # Example placeholder
    return 1
