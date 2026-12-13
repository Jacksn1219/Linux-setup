# Linux-setup
This repository is meant as a ready set installation of Linux ChachyOS inclluding the prefered toolkit for office and development work. Its a reproducible Linux workstation focused on software development, documentation and optional self-hosted services.


## Project structure
```
linux-setup/
│
├── README.md
├── LICENSE
│
├── scripts/
│   ├── install.py
│   ├── new-module.sh
│   └── core/
│       ├── __init__.py
│       ├── discover.py
│       ├── validate.py
│       └── models.py
│
├── shared/
│   ├── templates/
│   │   ├── README.md
│   │   ├── module.toml
│   │   ├── install.sh
│   │   └── packages.sh
│   │
│   └── lib/
│       ├── filesystem.sh
│       ├── logging.sh
│       └── ui.sh
│
├── base/
│   ├── README.md
│   ├── module.toml
│   ├── install.sh
│   ├── packages.sh
│   ├── assets/
│   ├── configs/
│   ├── docs/
│   ├── scripts/
│   └── templates/
│
├── development/
│   └── ...
│
├── security/
│   └── ...
│
├── office/
│   └── ...
│
├── gaming/
│   └── ...
│
├── virtualization/
│   └── ...
│
└── homelab/
    └── ...
```

