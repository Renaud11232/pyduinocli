from enum import StrEnum


class Shell(StrEnum):
    BASH = 'bash'
    ZSH = 'zsh'
    FISH = 'fish'
    POWERSHELL = 'powershell'