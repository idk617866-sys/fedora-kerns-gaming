# Fedora Kerns Gaming Edition

**A custom gaming-optimized Linux distribution based on Fedora Atomic and Bazzite**

## Features

- 🎮 **Gaming optimized** - Steam, Lutris, GameMode, MangoHud pre-installed
- 🚀 **Performance tweaks** - CPU scheduler, memory management, network tuning
- ⚡ **Fast boot** - GRUB timeout reduced to 1 second
- 🎨 **Custom theming** - Gaming wallpaper and Kerns Gaming icon theme
- 🛡️ **Immutable core** - Atomic updates with easy rollbacks
- 💻 **Works on everything** - Desktops, laptops, Steam Deck, ROG Ally, Legion Go

## Download

ISOs are available on the [Releases](https://github.com/YOUR_USERNAME/fedora-kerns-gaming/releases) page.

## Build from Source

1. Fork this repository
2. Add your `SIGNING_SECRET` to GitHub Secrets (from `cosign generate-key-pair`)
3. Push to main branch
4. GitHub Actions automatically builds the ISO

## Requirements

- GitHub account (free)
- Cosign for signing (https://github.com/sigstore/cosign)

## Credits

- Built on [Bazzite](https://github.com/ublue-os/bazzite)
- Powered by [Fedora Atomic](https://fedoraproject.org/atomic/)
- ISO generation via [bootc-image-builder](https://github.com/containers/bootc)

## License

MIT
