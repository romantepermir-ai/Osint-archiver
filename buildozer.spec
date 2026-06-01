[app]
title = "OSINT Archiver"
package.name = "osintarchiver"
package.domain = "org.osint"
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy,requests,beautifulsoup4
orientation = portrait
osx.python_version = 3
osx.kivy_version = 2.1.0
android.permissions = INTERNET
android.api = 30
android.minapi = 21
android.ndk = "23b"

[buildozer]
log_level = 2
warn_on_root = 0
