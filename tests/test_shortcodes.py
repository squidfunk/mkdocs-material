import importlib.util
import sys
import types

for name in (
    "mkdocs",
    "mkdocs.config",
    "mkdocs.config.defaults",
    "mkdocs.structure",
    "mkdocs.structure.files",
    "mkdocs.structure.pages",
):
    sys.modules.setdefault(name, types.ModuleType(name))

sys.modules["mkdocs.config.defaults"].MkDocsConfig = object
sys.modules["mkdocs.structure.files"].File = object
sys.modules["mkdocs.structure.files"].Files = object
sys.modules["mkdocs.structure.pages"].Page = object

spec = importlib.util.spec_from_file_location(
    "shortcodes", "material/overrides/hooks/shortcodes.py"
)
shortcodes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(shortcodes)


def test_option_single_segment():
    assert shortcodes.option("option") == "[`option`](#+option){ #+option }\n\n"


def test_option_nested_segment():
    assert (
        shortcodes.option("plugins.search.lang")
        == "[`lang`](#+plugins.search.lang){ #+plugins.search.lang }\n\n"
    )


def test_setting_single_segment():
    assert (
        shortcodes.setting("setting")
        == "`setting` { #setting }\n\n[setting]: #setting\n\n"
    )


def test_setting_nested_segment():
    assert (
        shortcodes.setting("theme.palette.primary")
        == "`primary` { #theme.palette.primary }\n\n[theme.palette.primary]: #theme.palette.primary\n\n"
    )
