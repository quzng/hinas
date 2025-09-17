bind = "0.0.0.0:8080"
workers = 10
wsgi_app = "config.wsgi:application"
preload = True
timeout = 120
accesslog = "-"
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s"'
