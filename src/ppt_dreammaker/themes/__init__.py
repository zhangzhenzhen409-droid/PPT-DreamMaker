"""Theme package - importing this module registers all built-in themes."""

from . import memphis  # noqa: F401
from . import handdrawn  # noqa: F401
from . import apple_keynote  # noqa: F401
from .registry import get_theme, list_themes  # noqa: F401
