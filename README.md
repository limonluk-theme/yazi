<p align="center">
    <img src="https://limonluk.com/icon-gece.svg" width="80" alt="Limonluk logo: a lemon slice with six coloured segments" />
    <h2 align="center">Limonluk for Yazi</h2>
</p>

<p align="center">A soft, dusky colour scheme where every ANSI colour is the colour its name says.<br><b>Gece</b> for the night, <b>Sabah</b> for the morning.</p>

## Usage

### 1. Install the flavor

With Yazi's package manager:

```sh
ya pkg add limonluk-theme/yazi:limonluk-gece
ya pkg add limonluk-theme/yazi:limonluk-sabah
```

Or by hand:

```sh
mkdir -p ~/.config/yazi/flavors
cp -r limonluk-gece.yazi limonluk-sabah.yazi ~/.config/yazi/flavors/
```

### 2. Select it in `~/.config/yazi/theme.toml`

```toml
[flavor]
dark = "limonluk-gece"
light = "limonluk-sabah"
```

Each flavor includes `tmtheme.xml`, so file previews use Limonluk syntax colours too.

### 3. Icon colours (optional)

`themes/` holds matching colours for Yazi's file-type icons. Append the one you want to your `theme.toml`:

```sh
cat themes/limonluk-gece.toml >> ~/.config/yazi/theme.toml
```

File colours follow the same conventions as the Limonluk vivid theme: directories blue, executables green, images and media magenta, archives red.

## Building

Everything is generated from the templates and `palette.json` (shared by all Limonluk ports):

```sh
python3 build.py flavor.template.toml --ext .toml --out /tmp/flavor
python3 build.py tmtheme.template.xml --ext .xml --out /tmp/tm
python3 build.py icons.template.toml --ext .toml --out themes
for v in limonluk-gece limonluk-sabah; do
  mv /tmp/flavor/$v.toml $v.yazi/flavor.toml
  mv /tmp/tm/$v.xml $v.yazi/tmtheme.xml
done
```

## Credits

This port is adapted from [rose-pine/yazi](https://github.com/rose-pine/yazi) by the [Rosé Pine](https://rosepinetheme.com) team and its contributors, including the syntax theme by arrrgi. Limonluk keeps Rosé Pine's neutrals and soft character, and reassigns the accents to the canonical ANSI hues. Please consider supporting [the Rosé Pine project](https://github.com/rose-pine).
