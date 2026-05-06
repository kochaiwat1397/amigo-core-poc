from __future__ import annotations

import importlib
from dataclasses import dataclass
from importlib.metadata import entry_points
from typing import Callable

from app.core.registry.use_cases import UseCaseManifest
from app.core.settings import LOCAL_USE_CASE_PLUGIN_MODULES, USE_CASE_PLUGIN_ENTRYPOINT_GROUP


@dataclass
class UseCasePlugin:
    plugin_id: str
    version: str
    display_name: str
    build_manifest: Callable[[object], UseCaseManifest]


def _load_plugin_from_module(module_path: str) -> UseCasePlugin:
    module = importlib.import_module(module_path)
    if not hasattr(module, "register"):
        raise AttributeError(f"Use-case module {module_path} must expose register()")
    plugin = module.register()
    if not isinstance(plugin, UseCasePlugin):
        raise TypeError(f"register() in {module_path} must return UseCasePlugin")
    return plugin


def load_use_case_plugins() -> list[UseCasePlugin]:
    plugins: dict[str, UseCasePlugin] = {}

    for module_path in LOCAL_USE_CASE_PLUGIN_MODULES:
        plugin = _load_plugin_from_module(module_path)
        plugins[plugin.plugin_id] = plugin

    try:
        discovered = entry_points(group=USE_CASE_PLUGIN_ENTRYPOINT_GROUP)
    except TypeError:
        discovered = entry_points().get(USE_CASE_PLUGIN_ENTRYPOINT_GROUP, [])

    for entrypoint in discovered:
        plugin = entrypoint.load()()
        if not isinstance(plugin, UseCasePlugin):
            raise TypeError(f"Entry point {entrypoint.name} must return UseCasePlugin")
        plugins.setdefault(plugin.plugin_id, plugin)

    return list(plugins.values())
