import os
import weakref

class Instrument:
    def on_load(self):
        raise NotImplementedError
    
    def before_measure(self):
        raise NotImplementedError
    
class VisaInstrument(Instrument):
    pass


class Channel:
    def __init__(self, name):
        self.name = name
        self._read = None
        self._set = None
        self._cache = weakref.WeakKeyDictionary()

    def getter(self, func):
        self._read = func
        return self

    def setter(self, func):
        self._set = func
        return self


    # This class is a descriptor, so it can be used as an attribute in an instrument class
    # It will return a bound version of the channel when accessed from an instance of the instrument
    def __get__(self, instance, owner):
        if instance is None:
            return self
        
        # This prevents alocation of a bound channel on each access
        if instance not in self._cache:
            self._cache[instance] = _InstrumentChannel(self, instance)
        return self._cache[instance]


class _InstrumentChannel:
    def __init__(self, channel, instance):
        self.channel = channel
        self._instance = instance

    def read(self):
        if self.channel._read is None:
            raise AttributeError("No getter defined for channel {} in instrument {}".format(self.channel.name, self._instance.__class__.__name__))
        return self.channel._read(self._instance)

    def set(self, *args, **kwargs):
        if self.channel._set is None:
            raise AttributeError("No setter defined for channel {} in instrument {}".format(self.channel.name, self._instance.__class__.__name__))
        return self.channel._set(self._instance, *args, **kwargs)


loaded_classes = []

def load_instrument_classes(plugin_folder='instruments'):
    base_classes = [Instrument, VisaInstrument, Channel]
    plugin_folder = os.path.join(os.path.dirname(__file__), plugin_folder)

    for filename in os.listdir(plugin_folder):
        if filename.endswith(".py"):
            path = os.path.join(plugin_folder, filename)
            name = os.path.splitext(filename)[0]

            with open(path, 'r') as f:
                code = f.read()

            
            plugin_globals = {pc.__name__: pc for pc in base_classes}
            exec(code, plugin_globals)


            for obj in plugin_globals.values():
                if isinstance(obj, type) and issubclass(obj, Instrument) and obj not in base_classes:
                    loaded_classes.append(obj)


