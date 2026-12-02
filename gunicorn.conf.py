# Gunicorn loads this file automatically (it sits next to manage.py).
# Uploading a video from admin to the storage bucket can take a few minutes,
# so allow long requests instead of the default 30 seconds.
timeout = 300
graceful_timeout = 30
workers = 1
threads = 4
