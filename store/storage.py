import re
from cloudinary_storage.storage import MediaCloudinaryStorage


def _fix_url(url_str):
    """Perbaiki URL Cloudinary yang rusak: 'https:/res...' -> 'https://res...'"""
    if url_str and re.match(r'^https:/[^/]', url_str):
        return 'https://' + url_str[7:]
    if url_str and re.match(r'^http:/[^/]', url_str):
        return 'http://' + url_str[6:]
    return url_str


class SafeMediaCloudinaryStorage(MediaCloudinaryStorage):
    """
    Cloudinary storage yang aman:
    - Jika nama file sudah merupakan URL lengkap (http:// / https://), langsung kembalikan.
    - Auto-perbaiki URL yang rusak satu slash (https:/xxx -> https://xxx).
    - Hindari double-prepending / encoding ganda saat upload.
    """

    def url(self, name):
        if not name:
            return ""
        name_str = str(name).strip()
        # Perbaiki URL rusak (satu slash) dulu
        name_str = _fix_url(name_str)
        # Jika sudah full URL, langsung return
        if name_str.startswith(('http://', 'https://')):
            return name_str
        return super().url(name_str)

    def _save(self, name, content):
        """Override _save: jika name sudah berupa URL Cloudinary, kembalikan langsung."""
        name_str = str(name).strip()
        name_str = _fix_url(name_str)
        if name_str.startswith(('http://', 'https://')):
            return name_str
        return super()._save(name, content)

