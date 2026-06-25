import sys, types
from importlib.abc import MetaPathFinder, Loader
from importlib.machinery import ModuleSpec

class MockLoader(Loader):
    def create_module(self, spec):
        mod = types.ModuleType(spec.name)
        mod.__path__ = []
        return mod

    def exec_module(self, mod):
        print(f"LOADING: {mod.__name__}")

class MockFinder(MetaPathFinder):
    def find_spec(self, fullname, path, target=None):
        prefixes = ["oaGui", "oaConfigurationManager", "oaStyle", "oaLogging", "oaComBroker", "oaStateCache", "loguru"]
        if any(fullname.startswith(p) for p in prefixes):
            return ModuleSpec(fullname, MockLoader(), is_package=True)
        return None

sys.meta_path.insert(0, MockFinder())

try:
    import oaGuiElements.Entry
except Exception as e:
    pass
