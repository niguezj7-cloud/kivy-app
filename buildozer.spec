[app]
title = Kivy-app
package.name = kivyapp
package.domain = org.pyforge
source.dir = .
source.include_exts = atlas,csv,gif,jpeg,jpg,json,kv,mp3,ogg,otf,png,py,ttf,txt,wav,webp
source.exclude_dirs = bin, build, dist, venv, tests, __pycache__
version = 0.1
requirements = python3,kivy
# python-for-android does not install dependencies of dependencies: add them above if the app
# crashes with an ImportError.
orientation = portrait
fullscreen = 0
android.permissions = android.permission.INTERNET, android.permission.CAMERA, android.permission.RECORD_AUDIO, android.permission.READ_EXTERNAL_STORAGE, android.permission.WRITE_EXTERNAL_STORAGE, android.permission.MANAGE_EXTERNAL_STORAGE, android.permission.POST_NOTIFICATIONS, android.permission.READ_MEDIA_IMAGES, android.permission.READ_MEDIA_VIDEO, android.permission.READ_MEDIA_AUDIO
android.api = 33
android.minapi = 21
android.archs = arm64-v8a
android.accept_sdk_license = True
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
