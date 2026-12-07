 [app]
title = SMANGGAR EXAM
package.name = smanggarexam
package.domain = id.sch.smanpesanggaran
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1.0
requirements = python3,kivy,pyjnius
orientation = portrait
fullscreen = 0
android.permissions = INTERNET
android.api = 35
android.minapi = 23
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

# Pin python-for-android to a stable release to avoid untested Python 3.14 recipe
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
