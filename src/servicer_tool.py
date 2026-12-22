"""On-demand Windows download for the Monthly Servicer Report Tool."""
from hashlib import sha256
from urllib.request import urlopen

import streamlit as st


VERSION = "v1.25.0"
FILENAME = f"ServicerReportTool-{VERSION}-win64.zip"
SIZE = 134_066_246
SHA256 = "17b34e6f6a4075b895b9b47324f28ab8900be147ff8afcc5c1d9fb19ecac3288"
BACKUP_URL = (
    "https://github.com/Arkiteko/clo-dashboard/releases/download/"
    f"servicer-tool-{VERSION}/{FILENAME}"
)


@st.cache_resource(show_spinner=False, max_entries=1)
def _verified_zip(url: str, size: int, digest: str) -> bytes:
    """Share one immutable copy across sessions, keyed by the release."""
    with urlopen(url, timeout=60) as response:
        data = response.read(size + 1)
    if len(data) != size or sha256(data).hexdigest() != digest:
        raise ValueError("The Servicer Report Tool ZIP failed its integrity check.")
    return data


def get_zip() -> bytes:
    """Streamlit calls this only when a visitor requests the download."""
    return _verified_zip(BACKUP_URL, SIZE, SHA256)
