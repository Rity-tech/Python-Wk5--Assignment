# Base Class
class Device:
    def _init_(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"
    

# Derived Class
class Smartphone(Device):
    def _init_(self, brand, model, os, storage):
        super()._init_(brand, model)
        self.os = os
        self.storage = storage
        self.apps = []

    def install_app(self, app_name):
        self.apps.append(app_name)
        print(f"{app_name} installed successfully!")

    def show_apps(self):
        return f"Installed apps: {', '.join(self.apps)}"
    
     def device_info(self):
        # Polymorphism: overrides base class method
        return f"{self.brand} {self.model} running {self.os} with {self.storage}GB storage"