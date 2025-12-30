import urllib.request


def get_request(url: str) -> str:
    """Returns a string of a decoded read file from the given url"""
    req = urllib.request.urlopen(url).read()
    req = req.decode('utf-8')
    print(req)
    return req
