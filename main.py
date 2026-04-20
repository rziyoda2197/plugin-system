# Plugin system
class Plugin:
    def __init__(self, name):
        self.name = name

    def execute(self):
        raise NotImplementedError("execute method must be implemented")

class PluginManager:
    def __init__(self):
        self.plugins = []

    def add_plugin(self, plugin):
        self.plugins.append(plugin)

    def execute_plugins(self):
        for plugin in self.plugins:
            plugin.execute()

# Misol uchun pluginlar
class HelloPlugin(Plugin):
    def execute(self):
        print("Salom!")

class ByePlugin(Plugin):
    def execute(self):
        print("Xayr!")

# Plugin systemni ishga tushirish
if __name__ == "__main__":
    manager = PluginManager()

    hello_plugin = HelloPlugin("Hello")
    bye_plugin = ByePlugin("Bye")

    manager.add_plugin(hello_plugin)
    manager.add_plugin(bye_plugin)

    manager.execute_plugins()
```

Kodda quyidagilar mavjud:

- `Plugin` classi: bu class pluginlarning asosiy classidir. Ushbu classda `name` attribute va `execute` methodi mavjud. `execute` methodi har bir plugin tomonidan implementatsiya qilinishi kerak.
- `PluginManager` classi: bu class pluginlarni boshqarish uchun mo'ljallangan. Ushbu classda `plugins` attribute mavjud, u pluginlarni saqlaydi. `add_plugin` methodi bilan pluginlar qo'shib bo'lishi mumkin, `execute_plugins` methodi bilan esa pluginlarning `execute` methodlari bajariladi.
- `HelloPlugin` va `ByePlugin` classlari: bu classlar misol uchun pluginlar. Ushbu classlar `Plugin` classidan inherit qiladi va `execute` methodini implementatsiya qiladi.
- `if __name__ == "__main__":` qismida plugin systemni ishga tushirish uchun misol berilgan. Misol uchun `HelloPlugin` va `ByePlugin` pluginlari qo'shib bo'lishi va `execute_plugins` methodi bajarilishi ko'rsatilgan.
