request_count = 0

def metrics():
    global request_count
    request_count += 1
    return f"app_requests_total {request_count}"