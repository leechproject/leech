<p align="center">
<img src="./assets/gitrepo/leechlogo.svg" alt="Leech Logo" style="width: 15%;" align="center" />
<img src="./assets/gitrepo/l33h.svg" alt="Leech TextLogo" style="width: 50%;" align="center" />
  <br>
  <br>
<b>Просто свобода<b/><br>
<b>Дотфайлы, основанные на Fabric<b/>
<p/>
<div align=center>

[![license](https://img.shields.io/github/license/leechproject/leech?style=for-the-badge&labelColor=000000&color=ffffff)](https://github.com/leechproject/leech/blob/main/LICENSE)
![lastcommit](https://img.shields.io/github/last-commit/leechproject/leech?style=for-the-badge&labelColor=000000&color=ffffff)
[![poweredby](https://img.shields.io/badge/framework-fabric-white?style=for-the-badge&labelColor=000000&color=ffffff)](https://wiki.ffpy.org/)
![repo size](https://img.shields.io/github/repo-size/leechproject/leech?style=for-the-badge&labelColor=000000&color=ffffff)
![repo stars](https://img.shields.io/github/stars/leechproject/leech?style=for-the-badge&labelColor=000000&color=ffffff)
</div>
<h6 align=center>

[English](https://github.com/leechproject/leech/blob/main/README.md) • Русский
</h6>

---

## Предпросмотр

https://github.com/user-attachments/assets/0e9e7d6c-be7c-4a10-bd03-221db65fe935

<div align="center">
  <br />
  <img width="49%" alt="screenshot-default" src="https://github.com/user-attachments/assets/eb66b17a-cb9d-4cb4-9fe2-ec81de676cba" />
  <img width="49%" alt="screenshot-undercover" src="https://github.com/user-attachments/assets/f32e2372-f627-4cc5-ace6-4e639d0f19c1" />
</div>

---

> [!WARNING]
> * В РАННЕЙ СТАДИИ РАЗРАБОТКИ. Это значит, что могут быть баги. Много. Как те, о которых мы в курсе, та и те, о которых нет.
> * На текущий момент поддерживаются только Hyprland, Niri и MangoWM.

---

## Зависимости (Имена пакетов идентичны Arch Linux)

#### Обязательные
* python
* python-gobject
* python-cairo
* gtk3
* gtk-layer-shell
* python-fabric-git (AUR)(TESTED ON r249.e8162e4)
* otf-font-awesome

#### Опциональные (для опциональных встроенных функций)

* wpctl or pactl
* brightnessctl
* grim
* gpu-screen-recorder
* mpv & libmpv
* webp-pixbuf-loader
* power-profiles-daemon
* bluez
* glib2

---

### Ручная установка

```sh
git clone https://github.com/leechproject/leech ~/.config/leech
```
### Запуск
```sh
python ~/.config/leech/main/main.py
```

---

## Автозапуск и бинды

Вам нужно самостоятельно добавить запуск шелла в автозапуск в конфиге своего ВМ.
**ОПЦИОНАЛЬНО:** создайте алиас для ctl, дабы не приходилось дублировать пути в биндах.

```sh
bash # даже не пытайтесь использовать fish для следующей команды

sudo tee /usr/local/bin/leectl >/dev/null <<'EOF'
#!/bin/sh
exec python "$HOME/.config/leech/main/ctl.py" "$@"
EOF
sudo chmod +x /usr/local/bin/leectl
```

Дальше, можно будет писать leectl вместо полного пути к файлу.

##### Хелпа CTL

```sh 
# leectl = <projectdir>/main/ctl.py
# доступные команды
leectl toggle cc | cc-full | launcher | wallpaper | battery | power | player
leectl apps [query] # вывести все, что можно прикрепить к доку
leectl pin | unpin [программа]
leectl pins # вывод прикрепленных к доку прог
leectl volume up | down
leectl brightness up | down
leectl stats # показывает сколько оперативы хавает
leectl reload # перезапуск шелла
```

##### Примеры биндов

``` 
# Hyprland (lua)
hl.bind("SUPER + comma", hl.dsp.exec_cmd("leectl toggle wallpaper"))
hl.bind("SUPER + Z", hl.dsp.exec_cmd("leectl toggle launcher"))
hl.bind("SUPER + P", hl.dsp.exec_cmd("leectl toggle player"))
hl.bind("SUPER + DELETE", hl.dsp.exec_cmd("leectl toggle power"))
hl.bind("SUPER + D", hl.dsp.exec_cmd("leectl toggle cc"))
hl.bind("SUPER + SHIFT + D", hl.dsp.exec_cmd("leectl toggle cc-full"))
hl.bind("XF86MonBrightnessUp", hl.dsp.exec_cmd("leectl brightness up"), { locked = true, repeating = true })
hl.bind("XF86MonBrightnessDown", hl.dsp.exec_cmd("leectl brightness down"), { locked = true, repeating = true })
hl.bind("XF86AudioRaiseVolume", hl.dsp.exec_cmd("leectl volume up"), { locked = true, repeating = true })
hl.bind("XF86AudioLowerVolume", hl.dsp.exec_cmd("leectl volume down"), { locked = true, repeating = true })
hl.bind("XF86AudioMute", hl.dsp.exec_cmd("leectl volume mute"), { locked = true, repeating = true })
```

```
# MangoWM
source=~/.config/leech/compositors/mango.conf # для предотвращения проблем с отображением
bind=super,D,spawn,leectl toggle cc
bind=super+shift,D,spawn,leectl toggle cc-full
bind=super,P,spawn,leectl toggle player
bind=super,comma,spawn,leectl toggle wallpaper
bind=super,Z,spawn,leectl toggle launcher
bind=super,delete,spawn,leectl toggle power
bindl=NONE,XF86AudioRaiseVolume,spawn,leectl volume up
bindl=NONE,XF86AudioLowerVolume,spawn,leectl volume down
bindl=NONE,XF86AudioMute,spawn,leectl volume mute
bindl=NONE,XF86MonBrightnessUp,spawn,leectl brightness up
bindl=NONE,XF86MonBrightnessDown,spawn,leectl brightness down
```

## Настройка шелла

[Автоген с комментами](https://github.com/leechproject/leech/blob/main/assets/gitrepo/config-example.conf)

> [!IMPORTANT]
> * Вам нужно будет перезагружать шелл после внсения изменений в его конфиг
