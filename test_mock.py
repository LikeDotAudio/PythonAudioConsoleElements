import sys
from unittest.mock import MagicMock
import tkinter as tk

# Mocks
class DummyMock: pass

class DummyDeferredTaskHandler:
    def _init_deferred_handler(self):
        pass
    def defer(self, ms, func, *args):
        # Using tk after to prevent instant crash before loop
        pass

sys.modules['oaConfigurationManager'] = MagicMock()
sys.modules['oaConfigurationManager.FileReaders.config_reader'] = MagicMock()
sys.modules['oaGui'] = MagicMock()
sys.modules['oaGui.Core.factory.base_widget_creator'] = MagicMock()
sys.modules['oaGui.Core.factory.base_widget_creator'].BaseWidgetCreator = type("BaseWidgetCreator", (object,), {})

sys.modules['oaGui.Hooks.registry.registry_widget_store'] = MagicMock()
def dummy_register(*args, **kwargs):
    def decorator(cls):
        return cls
    return decorator
sys.modules['oaGui.Hooks.registry.registry_widget_store'].RegistryWidgetStore.register = dummy_register

sys.modules['oaGui.Methods.formatting.i18n_utils'] = MagicMock()
sys.modules['oaGui.Methods.formatting.i18n_utils'].get_text = lambda x, default="": x or default

sys.modules['oaGui.Methods.processing.deferred_task_handler'] = MagicMock()
sys.modules['oaGui.Methods.processing.deferred_task_handler'].DeferredTaskHandler = DummyDeferredTaskHandler

sys.modules['oaGui.Workers.compositing.engine_visual_effects'] = MagicMock()
sys.modules['oaGui.Workers.compositing.sync_behavior'] = MagicMock()
sys.modules['oaGui.Workers.compositing.sync_behavior'].SyncBehavior = type("SyncBehavior", (object,), {})

sys.modules['oaStyle.Core.style'] = MagicMock()
sys.modules['oaStyle.Core.style'].DEFAULT_THEME = "dark"
sys.modules['oaStyle.Core.style'].THEMES = {"dark": {}}

sys.modules['oaLogging.Methods.matrix_gate'] = MagicMock()
sys.modules['oaComBroker.Core.event_bus'] = MagicMock()

try:
    from oaGuiElements.Core.Knobs.knob.Core.knob import BuilderKnobCreator
    print("Successfully imported BuilderKnobCreator!")
    root = tk.Tk()
    config_data = {
        "width": 100,
        "height": 100,
        "value_default": 50,
        "value_min": 0,
        "value_max": 100,
        "label": "Test Knob"
    }
    
    # Bypass BaseWidgetCreator and call _assemble_ui directly
    builder = BuilderKnobCreator()
    frame, canvas = builder._assemble_ui(root, config_data, context=None)
    frame.pack()
    print("Successfully assembled Knob UI!")
    # Test passed
    root.destroy()
except Exception as e:
    import traceback
    traceback.print_exc()
