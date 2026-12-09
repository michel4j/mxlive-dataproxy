from django.urls import path, register_converter
import downloads.views as views


class ArchivePathConverter:
    regex = r"[^.]+\.tar\.gz"

    def to_python(self, value):
        return value

    def to_url(self, value):
        return value


register_converter(ArchivePathConverter, "archive_path")

urlpatterns = [
    path("data/create/", views.CreatePath.as_view()),
    path("files/archive/<slug:key>/<archive_path:path>", views.send_archive),
    path("files/snapshot/<slug:key>/<path:path>", views.send_snapshot),
    path("files/thumbnail/<slug:key>/<path:path>", views.SendThumbnail.as_view()),
    path("files/raw/<slug:key>/<path:path>", views.send_file),
    path("files/frame/<slug:key>/<path:path>/<slug:brightness>.png", views.SendFrame.as_view()),
]
