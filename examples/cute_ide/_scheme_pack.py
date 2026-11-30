"""SchemePack is a color scheme of Cute IDE in a folder of its own, as an
artist makes one: its colors, and the backgrounds behind the kinds of
lines of code with the pictures they show."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
from typing import TYPE_CHECKING

from ._color_scheme import ColorScheme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Sequence, Tuple

  Fill = Dict[str, Any]


class SchemePack:
  """
  A color scheme in a folder: 'scheme.json' and the pictures it names,
  by paths inside the folder. It is chosen as any scheme is, by its
  name, see 'ColorScheme.setPacks'; 'scheme.json' holds:

  - 'name', the scheme's name, and optionally 'author' and
    'description';
  - 'placeholder', optionally: true where the pictures are placeholder
    art, drawn by code, waiting for an artist's own; the settings say
    so;
  - 'base', optionally, the scheme Cute IDE comes with its colors start
    from, 'Cute Dark' by default, and 'colors', what it changes of them,
    as a scheme the user saves; see 'ColorScheme';
  - 'fonts', optionally: the families of the font of code, the one
    preferred first; the first one the machine has is used, see
    'CodeStyle.findFamily', and the fixed font of the system where it
    has none of them;
  - 'pools', optionally: named lists of pictures, from which windows
    draw;
  - 'regions': for a kind of line or a block, its fill.

  The kinds, as 'LineRegions' finds them: 'class', 'def', 'decorator',
  'docstring', 'comment', 'import', 'code'; the blocks: 'defBody',
  'classBody', 'module'. A line takes the first fill along its kind,
  then the blocks it stands in, the innermost first, then 'code'; see
  'findFill'. A kind or block with no fill gives the line to the next,
  and a line with none at all has the background its colors give it.

  A fill is one of:

  - {"color": "#rrggbb"} or "#rrggbbaa", the last two for opacity;
  - {"image": PATH, "opacity": 0.15, "mode": "tile"}: a picture drawn
    faint behind the lines. "tile" repeats it down and across the
    document, so it scrolls with the code; "fixed" spreads it over the
    view, held still, and the lines of the kind show what of it lies
    behind them;
  - {"window": POOL, "opacity": 0.25}: for 'docstring', 'classBody'
    and 'defBody' only. Each docstring or body is a window into a
    picture of its own, drawn from the pool once for what it belongs
    to and kept, see 'ArtDistributor'. The picture stands still in the
    view, covering it; as the text scrolls, the window slides over it
    and shows what lies behind.

  'load' refuses a scheme it cannot read whole, naming the file and the
  key: a name it does not know, a value of the wrong kind, a color that
  is none, a picture that is not there.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def readColor(text: Any, where: str) -> Tuple[int, int, int, int]:
    """
    Gives a color, '#rrggbb' or '#rrggbbaa', as red, green, blue and
    opacity from 0 to 255.

    Raises
    ------

    ValueError
      The text is no such color.
    """
    if not isinstance(text, str) or len(text) not in (7, 9) or (
        not text.startswith('#')):
      raise ValueError("%s: a color is '#rrggbb' or '#rrggbbaa', not %r."
                       % (where, text))
    try:
      values = [int(text[i:i + 2], 16) for i in range(1, len(text), 2)]
    except ValueError:
      raise ValueError("%s: a color is '#rrggbb' or '#rrggbbaa', not %r."
                       % (where, text))
    return tuple(values + [255] * (4 - len(values)))

  @staticmethod
  def readOpacity(value: Any, default: float, where: str) -> float:
    """
    Gives an opacity from 0 to 1, the default where none is given.

    Raises
    ------

    ValueError
      The value is no number from 0 to 1.
    """
    if value is None:
      return default
    if isinstance(value, bool) or not isinstance(value, (int, float)) or (
        not 0 <= value <= 1):
      raise ValueError('%s: an opacity is a number from 0 to 1, not %r.'
                       % (where, value))
    return float(value)

  @classmethod
  def findFolders(cls, *roots: str) -> Dict[str, str]:
    """Gives the folders of schemes in folders, by the folder's name:
    each folder in them with a 'scheme.json'; a name in a later folder
    replaces the one before."""
    found = {}
    for root in roots:
      if not os.path.isdir(root):
        continue
      for name in sorted(os.listdir(root)):
        folder = os.path.join(root, name)
        if os.path.isfile(os.path.join(folder, cls.FILE)):
          found[name] = folder
    return found

  @classmethod
  def load(cls, folder: str) -> SchemePack:
    """
    Gives the scheme in a folder.

    Raises
    ------

    ValueError
      'scheme.json' is not there, is no JSON, or holds what a scheme does
      not; see the class.
    """
    path = os.path.join(folder, cls.FILE)
    try:
      with open(path, encoding='utf-8') as file:
        record = json.load(file)
    except OSError as refusal:
      raise ValueError('%s cannot be read: %s' % (path, refusal))
    except ValueError as refusal:
      raise ValueError('%s is no JSON: %s' % (path, refusal))
    if not isinstance(record, dict):
      raise ValueError('%s holds no object.' % path)
    unknown = set(record) - set(cls.KEYS)
    if unknown:
      raise ValueError('%s: there is no key %s; there are %s.' % (
          path, ', '.join(sorted(unknown)), ', '.join(cls.KEYS)))
    pack = cls()
    pack.__pack_folder__ = os.path.abspath(folder)
    for key in ('name', 'author', 'description'):
      value = record.get(key, '')
      if not isinstance(value, str) or (key == 'name' and not value):
        raise ValueError("%s: '%s' is a text%s, not %r." % (
            path, key, ' that is not empty' if key == 'name' else '',
            value))
      setattr(pack, '__pack_%s__' % key, value)
    placeholder = record.get('placeholder', False)
    if not isinstance(placeholder, bool):
      raise ValueError("%s: 'placeholder' is true or false, not %r." % (
          path, placeholder))
    pack.__pack_placeholder__ = placeholder
    base = record.get('base', ColorScheme.DEFAULT)
    if base not in ColorScheme.PRESETS:
      raise ValueError("%s: 'base' is one of %s, not %r." % (
          path, ', '.join(ColorScheme.PRESETS), base))
    colors = record.get('colors', {})
    if not isinstance(colors, dict):
      raise ValueError("%s: 'colors' is an object, not %r." % (
          path, colors))
    made = dict(ColorScheme.PRESETS[base])
    for color, look in colors.items():
      if color not in made:
        raise ValueError("%s: there is no color %r; there are %s." % (
            path, color, ', '.join(sorted(made))))
      if not isinstance(look, str):
        raise ValueError('%s: the color %s is a text, not %r.' % (
            path, color, look))
      try:
        ColorScheme.readLook(color, look)
      except ValueError as refusal:
        raise ValueError('%s: %s' % (path, refusal))
      made[color] = look
    pack.__pack_base__, pack.__pack_colors__ = base, made
    fonts = record.get('fonts', [])
    if not isinstance(fonts, list) or not all(
        isinstance(font, str) and font.strip() for font in fonts):
      raise ValueError("%s: 'fonts' is a list of families of fonts, not "
                       "%r." % (path, fonts))
    pack.__pack_fonts__ = tuple(fonts)
    pools = record.get('pools', {})
    if not isinstance(pools, dict):
      raise ValueError("%s: 'pools' is an object, not %r." % (path, pools))
    for name, pictures in pools.items():
      where = '%s, pool %s' % (path, name)
      if not isinstance(pictures, list) or not pictures:
        raise ValueError('%s: a pool is a list of pictures, not %r.' % (
            where, pictures))
      pack.__pack_pools__[name] = tuple(
          pack._findPicture(picture, where) for picture in pictures)
    regions = record.get('regions', {})
    if not isinstance(regions, dict):
      raise ValueError("%s: 'regions' is an object, not %r." % (
          path, regions))
    for kind, fill in regions.items():
      pack.__pack_fills__[kind] = pack._readFill(
          kind, fill, '%s, region %s' % (path, kind))
    return pack

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  FILE = 'scheme.json'
  KEYS = ('name', 'author', 'description', 'placeholder', 'base',
          'colors', 'fonts', 'pools', 'regions')
  #  The kinds of lines and the blocks a fill is given to.
  KINDS = ('class', 'def', 'decorator', 'docstring', 'comment', 'import',
           'code', 'defBody', 'classBody', 'module')
  #  The kinds a window is given to: spans with something they belong to.
  WINDOWS = ('docstring', 'defBody', 'classBody')
  MODES = ('tile', 'fixed')

  #  Fallback Variables

  #  Private Variables
  __pack_folder__ = None
  __pack_name__ = ''
  __pack_author__ = ''
  __pack_description__ = ''
  __pack_placeholder__ = False
  __pack_base__ = None
  __pack_colors__ = None
  __pack_fonts__ = ()
  __pack_pools__ = None
  __pack_fills__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self) -> None:
    """An empty scheme; 'load' gives one read from a folder."""
    self.__pack_pools__ = {}
    self.__pack_fills__ = {}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getName(self) -> str:
    """Gives the scheme's name."""
    return self.__pack_name__

  def getBase(self) -> str:
    """Gives the scheme Cute IDE comes with whose colors this one's
    start from."""
    return self.__pack_base__

  def getFonts(self) -> Tuple[str, ...]:
    """Gives the families of the font of code the scheme names, the one
    preferred first; none where it names none."""
    return self.__pack_fonts__

  def getColors(self) -> Dict[str, str]:
    """Gives the scheme's colors: those of its base, with its own."""
    return dict(self.__pack_colors__)

  def isPlaceholder(self) -> bool:
    """Tells whether its pictures are placeholder art, drawn by code,
    waiting for an artist's own."""
    return self.__pack_placeholder__

  def getAuthor(self) -> str:
    """Gives who made the scheme, '' where it does not say."""
    return self.__pack_author__

  def getDescription(self) -> str:
    """Gives what the scheme says of itself, '' where nothing."""
    return self.__pack_description__

  def getFolder(self) -> Optional[str]:
    """Gives the folder the scheme was read from."""
    return self.__pack_folder__

  def getPool(self, name: str) -> Tuple[str, ...]:
    """
    Gives the pictures of a pool, full paths.

    Raises
    ------

    KeyError
      The scheme has no pool of the name.
    """
    if name not in self.__pack_pools__:
      raise KeyError("The scheme '%s' has no pool '%s'." % (
          self.__pack_name__, name))
    return self.__pack_pools__[name]

  def getFill(self, kind: str) -> Optional[Fill]:
    """Gives the fill of a kind of line or a block, None where the scheme
    gives it none."""
    fill = self.__pack_fills__.get(kind)
    return None if fill is None else dict(fill)

  def findFill(self, kind: str, blocks: Sequence[str]
               ) -> Optional[Tuple[str, Fill]]:
    """Gives the kind or block whose fill a line takes, and the fill:
    the first along the line's kind, unless it is 'code', then its
    blocks, the innermost first, then 'code'; None where none has a
    fill."""
    chain = ([] if kind == 'code' else [kind]) + list(blocks) + ['code']
    for name in chain:
      fill = self.__pack_fills__.get(name)
      if fill is not None:
        return name, dict(fill)
    return None

  def findPictures(self) -> List[str]:
    """Gives every picture the scheme names, once each."""
    found = []
    for fill in self.__pack_fills__.values():
      if 'image' in fill and fill['image'] not in found:
        found.append(fill['image'])
    for pictures in self.__pack_pools__.values():
      found.extend(p for p in pictures if p not in found)
    return found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findPicture(self, picture: Any, where: str) -> str:
    """
    Gives the full path of a picture the scheme names.

    Raises
    ------

    ValueError
      The name is no text, leads out of the scheme's folder, or names no
      file.
    """
    if not isinstance(picture, str) or not picture:
      raise ValueError('%s: a picture is a path in the folder, not %r.' % (
          where, picture))
    folder = self.__pack_folder__
    path = os.path.normpath(os.path.join(folder, picture))
    if os.path.isabs(picture) or os.path.commonpath([folder, path]) != (
        folder):
      raise ValueError('%s: the picture %r is outside the folder.' % (
          where, picture))
    if not os.path.isfile(path):
      raise ValueError('%s: there is no picture %r.' % (where, picture))
    return path

  def _readFill(self, kind: str, fill: Any, where: str) -> Fill:
    """
    Gives a fill as the scheme is to keep it: a color as its numbers, a
    picture as its full path, with the defaults put in.

    Raises
    ------

    ValueError
      The kind, the fill or a value of it is not one a scheme takes.
    """
    if kind not in self.KINDS:
      raise ValueError('%s: there is no kind %r; there are %s.' % (
          where, kind, ', '.join(self.KINDS)))
    if not isinstance(fill, dict) or len(
        set(fill) & {'color', 'image', 'window'}) != 1:
      raise ValueError("%s: a fill is an object with one of 'color', "
                       "'image' or 'window', not %r." % (where, fill))
    if 'color' in fill:
      if set(fill) != {'color'}:
        raise ValueError("%s: a color takes nothing more, not %s." % (
            where, ', '.join(sorted(set(fill) - {'color'}))))
      return {'color': self.readColor(fill['color'], where)}
    if 'image' in fill:
      unknown = set(fill) - {'image', 'opacity', 'mode'}
      if unknown:
        raise ValueError("%s: a picture takes 'opacity' and 'mode', not "
                         "%s." % (where, ', '.join(sorted(unknown))))
      mode = fill.get('mode', 'tile')
      if mode not in self.MODES:
        raise ValueError('%s: the mode is one of %s, not %r.' % (
            where, ', '.join(self.MODES), mode))
      return {'image': self._findPicture(fill['image'], where),
              'opacity': self.readOpacity(fill.get('opacity'), 0.15, where),
              'mode': mode}
    unknown = set(fill) - {'window', 'opacity'}
    if unknown:
      raise ValueError("%s: a window takes 'opacity', not %s." % (
          where, ', '.join(sorted(unknown))))
    if kind not in self.WINDOWS:
      raise ValueError('%s: a window is for %s, not %r.' % (
          where, ', '.join(self.WINDOWS), kind))
    if fill['window'] not in self.__pack_pools__:
      raise ValueError("%s: the scheme has no pool %r." % (
          where, fill['window']))
    return {'window': fill['window'],
            'opacity': self.readOpacity(fill.get('opacity'), 0.25, where)}
