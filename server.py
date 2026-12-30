#learned through freeCodeCamp
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

PORT = 8098
handler = partial(SimpleHTTPRequestHandler, directory = "static")# life hack set the directory to static so that it auto goes there
print (f"Serving on http://localhost:{PORT}") #this stuff is supposed to send a page to a webpage? or something??
ThreadingHTTPServer(("0.0.0.0", PORT), handler).serve_forever() # for my tailscale