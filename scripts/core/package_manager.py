from core.models import Package

class PackageManager:
    @staticmethod
    def install_package(package: Package) -> None:
        match package.manager:
            case "pacman": # subprocess.run(...)
                print(f"Installing {package.name} using pacman")
            case "aur":
                print(f"Installing {package.name} using AUR")
            case "flatpak":
                print(f"Installing {package.name} using Flatpak")
            case _:
                raise ValueError(
                    f"Unknown package manager '{package.manager}'."
                )
