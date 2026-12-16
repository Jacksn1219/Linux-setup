from scripts.core.package_manager import PackageManager

def install_modules(modules):
    for module in modules:
        print(f"\nInstalling module: {module.name}")

        for package in module.packages:
            PackageManager.install_package(package)

        print(f"Running {module.install_script.name}")
