import sys
import types
from importlib.abc import MetaPathFinder, Loader
from importlib.machinery import ModuleSpec
from unittest.mock import MagicMock

class MockLoader(Loader):
    def create_module(self, spec):
        mod = types.ModuleType(spec.name)
        mod.__path__ = []
        return mod

    def exec_module(self, mod):
        fullname = mod.__name__
        if fullname == "oaGui.Core.factory.base_widget_creator":
            mod.BaseWidgetCreator = type("BaseWidgetCreator", (object,), {})
        elif fullname == "oaGui.Workers.compositing.sync_behavior":
            mod.SyncBehavior = type("SyncBehavior", (object,), {})
        elif fullname == "oaGui.Hooks.registry.registry_widget_store":
            def dummy_register(*args, **kwargs):
                def decorator(cls):
                    for name in args:
                        import sys
                        sys.modules['mock_init'].WIDGET_REGISTRY[name] = cls
                    return cls
                return decorator
            mod.RegistryWidgetStore = type("RegistryWidgetStore", (object,), {"register": dummy_register})
        elif fullname == "oaGui.Methods.processing.deferred_task_handler":
            class DummyDeferredTaskHandler:
                def _init_deferred_handler(self): pass
                def defer(self, ms, func, *args): pass
            mod.DeferredTaskHandler = DummyDeferredTaskHandler
        elif fullname == "oaGui.Methods.formatting.i18n_utils":
            mod.get_text = lambda x, default="": x or default
        elif fullname == "oaStyle.Core.style":
            mod.DEFAULT_THEME = "dark"
            mod.THEMES = {"dark": {}}
        elif fullname == "oaConfigurationManager.FileReaders.config_reader":
            class ConfigMock:
                @staticmethod
                def get_instance(): return MagicMock()
            mod.Config = ConfigMock

class MockFinder(MetaPathFinder):
    def find_spec(self, fullname, path, target=None):
        prefixes = ["oaGui", "oaConfigurationManager", "oaStyle", "oaLogging", "oaComBroker", "oaStateCache", "loguru"]
        if any(fullname.startswith(p) for p in prefixes):
            return ModuleSpec(fullname, MockLoader(), is_package=True)
        return None

WIDGET_REGISTRY = {}
sys.meta_path.insert(0, MockFinder())

print("MockImporter initialized successfully")
