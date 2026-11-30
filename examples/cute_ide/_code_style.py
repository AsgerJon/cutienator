"""CodeStyle is the look of code in Cute IDE: the font and the colors."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QRect, Qt
from cutienator.QtGui import QColor, QFont, QFontDatabase
from cutienator.QtGui import QFontMetricsF, QPixmap, QTextCharFormat
from worktoy.waitaminute import MissingVariable

from ._color_scheme import ColorScheme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, Optional, Sequence

  from ._art_distributor import ArtDistributor
  from ._scheme_pack import SchemePack


class CodeStyle:
  """
  The look of code in Cute IDE, the same in every editor: a font, the
  fixed font of the system or a family the user chose, at a size the
  user zooms; the colors of the kinds of spans 'PythonLexer' finds, and
  the colors the editor draws its parts with, from the color scheme set
  by 'setScheme', see 'ColorScheme', 'Cute Dark' until one is set. A
  color, a font or a format is made once and kept, as each is asked for
  at every paint; what is given is not to be changed. Setting a scheme
  or a font makes them anew; what holds one already, as a document
  highlighted, is to be made again by its owner.

  The scheme in a folder set by 'setSchemePack', None for none, gives the
  kinds of lines and the blocks backgrounds of its own, before the
  scheme's; see 'SchemePack'. Its pictures are read once and kept, and
  so is each picture made to a size; the windows of the pack draw their
  pictures through the 'ArtDistributor' set by 'setArtDistributor'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def getFont(cls) -> QFont:
    """Gives the font of code."""
    if cls.__made_font__ is None:
      if cls.__font_family__:
        font = QFont(cls.__font_family__)
      else:
        font = QFontDatabase.systemFont(
            QFontDatabase.SystemFont.FixedFont)
      font.setPointSizeF(cls.__font_size__)
      cls.__made_font__ = font
    return cls.__made_font__

  @classmethod
  def getAdvance(cls) -> float:
    """Gives how wide a character of the font of code is."""
    if cls.__made_advance__ is None:
      cls.__made_advance__ = QFontMetricsF(
          cls.getFont()).horizontalAdvance('M')
    return cls.__made_advance__

  @classmethod
  def getFontSize(cls) -> float:
    """Gives the size of the font of code, in points."""
    return cls.__font_size__

  @classmethod
  def setFontSize(cls, size: float) -> None:
    """Sets the size of the font of code, from 6 to 40 points."""
    cls.__font_size__ = max(6.0, min(40.0, float(size)))
    cls.__made_font__ = None
    cls.__made_advance__ = None

  @staticmethod
  def findFamily(families: Sequence[str]) -> str:
    """Gives the first of families of fonts the machine has, '' where
    it has none of them, for the fixed font of the system."""
    there = set(QFontDatabase.families())
    for family in families:
      if family in there:
        return family
    return ''

  @classmethod
  def getFontFamily(cls) -> str:
    """Gives the family of the font of code, '' for the fixed font of the
    system."""
    return cls.__font_family__

  @classmethod
  def setFontFamily(cls, family: str) -> None:
    """Sets the family of the font of code, '' for the fixed font of the
    system."""
    if family != cls.__font_family__:
      cls.__font_family__ = family
      cls.__made_font__ = None
      cls.__made_advance__ = None
      cls.__made_formats__ = {}

  @classmethod
  def getScheme(cls) -> Dict[str, str]:
    """Gives the color scheme in use; see 'ColorScheme'."""
    if cls.__code_scheme__ is None:
      cls.setScheme(ColorScheme.PRESETS[ColorScheme.DEFAULT])
    return dict(cls.__code_scheme__)

  @classmethod
  def setScheme(cls, scheme: Dict[str, str]) -> None:
    """
    Sets the color scheme, a color of every name; see 'ColorScheme'.

    Raises
    ------

    ValueError
      A value is no color, or the scheme lacks a color of 'ColorScheme'.
    """
    colors, bold, italic = {}, set(), set()
    for name, _, _ in ColorScheme.ENTRIES:
      if name not in scheme:
        raise ValueError("The color scheme has no color '%s'." % name)
    for name, value in scheme.items():
      rgb, isBold, isItalic = ColorScheme.readLook(name, value)
      colors[name] = rgb
      if isBold:
        bold.add(name)
      if isItalic:
        italic.add(name)
    cls.__code_scheme__ = dict(scheme)
    cls.__code_colors__ = colors
    cls.__bold_kinds__ = frozenset(bold)
    cls.__italic_kinds__ = frozenset(italic)
    cls.__made_colors__ = {}
    cls.__made_formats__ = {}

  @classmethod
  def getColor(cls, name: str, alpha: int = 255) -> QColor:
    """
    Gives a color of code or of the editor by its name.

    Raises
    ------

    KeyError
      There is no color of that name.
    """
    made = cls.__made_colors__.get((name, alpha))
    if made is not None:
      return made
    if cls.__code_scheme__ is None:
      cls.setScheme(ColorScheme.PRESETS[ColorScheme.DEFAULT])
    colors = cls.__code_colors__
    if name not in colors:
      infoSpec = """CodeStyle has no color named '%s'; it has: %s."""
      raise KeyError(infoSpec % (name, ', '.join(sorted(colors))))
    if colors[name] is None:
      raise ValueError("The color scheme gives '%s' no color; see "
                       "'getRegionColor'." % name)
    made = QColor(*colors[name], alpha)
    cls.__made_colors__[(name, alpha)] = made
    return made

  @classmethod
  def getRegionColor(cls, kind: str) -> Optional[QColor]:
    """Gives the background of a kind of line, as 'class', or None when
    the scheme gives it none; see 'LineRegions'."""
    if cls.__code_scheme__ is None:
      cls.setScheme(ColorScheme.PRESETS[ColorScheme.DEFAULT])
    name = '%s background' % kind
    if cls.__code_colors__[name] is None:
      return None
    return cls.getColor(name)

  @classmethod
  def getSchemePack(cls) -> Optional[SchemePack]:
    """Gives the scheme in a folder in use, None for none."""
    return cls.__scheme_pack__

  @classmethod
  def setSchemePack(cls, pack: Optional[SchemePack]) -> None:
    """Sets the scheme in a folder whose pictures are shown, None for
    none; the pictures read of the one before are let go."""
    if pack is not cls.__scheme_pack__:
      cls.__scheme_pack__ = pack
      cls.__made_pictures__ = {}
      cls.__made_sizes__ = {}

  @classmethod
  def getArtDistributor(cls) -> ArtDistributor:
    """
    Gives what grants the windows of the scheme in a folder their pictures.

    Raises
    ------

    MissingVariable
      'setArtDistributor' has not been called.
    """
    if cls.__art_distributor__ is None:
      raise MissingVariable(cls, '__art_distributor__', 'ArtDistributor')
    return cls.__art_distributor__

  @classmethod
  def setArtDistributor(cls, distributor: ArtDistributor) -> None:
    """Sets what grants the windows of the scheme in a folder their
    pictures."""
    cls.__art_distributor__ = distributor

  @classmethod
  def getPicture(cls, path: str) -> QPixmap:
    """
    Gives a picture of the scheme in a folder, read once.

    Raises
    ------

    ValueError
      Qt cannot read the file as a picture.
    """
    made = cls.__made_pictures__.get(path)
    if made is None:
      made = QPixmap(path)
      if made.isNull():
        raise ValueError('%s cannot be read as a picture.' % path)
      cls.__made_pictures__[path] = made
    return made

  @classmethod
  def getWidePicture(cls, path: str, width: int, least: int) -> QPixmap:
    """Gives a picture made as wide as given, and at least as high as
    given, by its proportions; made once for each size."""
    key = ('wide', path, width, least)
    made = cls.__made_sizes__.get(key)
    if made is None:
      picture = cls.getPicture(path)
      made = picture.scaledToWidth(
          max(1, width), Qt.TransformationMode.SmoothTransformation)
      if made.height() < least:
        made = picture.scaledToHeight(
            least, Qt.TransformationMode.SmoothTransformation)
      cls.__made_sizes__[key] = made
    return made

  @classmethod
  def getCoverPicture(cls, path: str, width: int, height: int) -> QPixmap:
    """Gives a picture made to cover a size, by its proportions, its
    middle cut to the size; made once for each size."""
    key = ('cover', path, width, height)
    made = cls.__made_sizes__.get(key)
    if made is None:
      scaled = cls.getPicture(path).scaled(
          max(1, width), max(1, height),
          Qt.AspectRatioMode.KeepAspectRatioByExpanding,
          Qt.TransformationMode.SmoothTransformation)
      made = scaled.copy(QRect((scaled.width() - width) // 2,
                               (scaled.height() - height) // 2,
                               width, height))
      cls.__made_sizes__[key] = made
    return made

  @classmethod
  def hasRegions(cls) -> bool:
    """Tells whether the scheme gives any kind of line a background."""
    if cls.__code_scheme__ is None:
      cls.setScheme(ColorScheme.PRESETS[ColorScheme.DEFAULT])
    return any(cls.__code_colors__[name] is not None
               for name in ColorScheme.REGIONS)

  @classmethod
  def getFormat(cls, kind: str) -> QTextCharFormat:
    """Gives the format of a kind of span, as 'keyword', or of a kind of
    output, as 'error'."""
    made = cls.__made_formats__.get(kind)
    if made is not None:
      return made
    if cls.__code_scheme__ is None:
      cls.setScheme(ColorScheme.PRESETS[ColorScheme.DEFAULT])
    made = QTextCharFormat()
    made.setForeground(cls.getColor(kind))
    if kind in cls.__bold_kinds__:
      made.setFontWeight(QFont.Weight.Bold)
    if kind in cls.__italic_kinds__:
      made.setFontItalic(True)
    if kind == 'link':
      made.setFontUnderline(True)
    cls.__made_formats__[kind] = made
    return made

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __font_size__ = 10.5
  __made_font__ = None
  __made_advance__ = None
  __made_colors__ = {}
  __made_formats__ = {}
  __font_family__ = ''
  #  The scheme in use, and the colors, bold and italic kinds read off it.
  __code_scheme__ = None
  __code_colors__ = None
  __bold_kinds__ = None
  __italic_kinds__ = None
  #  The scheme in a folder whose pictures are shown, what grants its
  #  windows their pictures, and its pictures as read and as made to a
  #  size.
  __scheme_pack__ = None
  __art_distributor__ = None
  __made_pictures__ = {}
  __made_sizes__ = {}

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
