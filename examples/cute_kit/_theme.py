"""Theme gives the examples of cutienator their dark look, and the colors
their own widgets draw with."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QRect
from cutienator.QtGui import QBrush, QColor, QPainter, QPalette, QPixmap
from cutienator.QtWidgets import QApplication

if TYPE_CHECKING:  # pragma: no cover, no mutate
  pass


class Theme:
  """
  The colors of the examples of cutienator. 'apply' gives the
  application Qt's style 'Fusion' with a dark palette made of them. The
  widgets an example draws itself, as a toolbox or a canvas, ask
  'getColor' for theirs, so all of it is one look.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def getColor(name: str, alpha: int = 255) -> QColor:
    """
    Gives the color of the theme of a name, as 'highlight'. Each color
    is made once and kept, as a widget draws with the same colors every
    time it is drawn; so the color given is not to be changed.

    Raises
    ------

    KeyError
      The theme has no color of that name.
    """
    made = Theme.__made_colors__.get((name, alpha))
    if made is not None:
      return made
    colors = Theme.__theme_colors__
    if name not in colors:
      infoSpec = """Theme has no color named '%s'; it has: %s."""
      raise KeyError(infoSpec % (name, ', '.join(sorted(colors))))
    red, green, blue = colors[name]
    made = QColor(red, green, blue, alpha)
    Theme.__made_colors__[(name, alpha)] = made
    return made

  @staticmethod
  def createCheckerBrush(cell: int = 8) -> QBrush:
    """Gives a brush of gray squares, a cell wide each, which shows where
    a picture is transparent."""
    pixmap = QPixmap(2 * cell, 2 * cell)
    pixmap.fill(Theme.getColor('checker light'))
    painter = QPainter(pixmap)
    dark = Theme.getColor('checker dark')
    painter.fillRect(QRect(0, 0, cell, cell), dark)
    painter.fillRect(QRect(cell, cell, cell, cell), dark)
    painter.end()
    return QBrush(pixmap)

  @classmethod
  def apply(cls, app: QApplication) -> None:
    """Gives the application Qt's style 'Fusion' and the dark palette of
    the theme."""
    QApplication.setStyle('Fusion')
    palette = QPalette()
    for role, name in cls.__palette_roles__:
      palette.setColor(role, cls.getColor(name))
    disabled = QPalette.ColorGroup.Disabled
    for role in cls.__dimmed_roles__:
      palette.setColor(disabled, role, cls.getColor('muted'))
    QApplication.setPalette(palette)
    font = app.font()
    font.setPointSizeF(9.5)
    QApplication.setFont(font)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  Each color of the theme, by its name, as red, green and blue.
  __theme_colors__ = {
      'window':        (56, 56, 60),
      'base':          (38, 38, 42),
      'alternate':     (48, 48, 53),
      'button':        (66, 66, 71),
      'text':          (224, 224, 228),
      'muted':         (138, 138, 146),
      'highlight':     (226, 108, 154),
      'bright':        (255, 255, 255),
      'canvas':        (31, 31, 34),
      'frame':         (18, 18, 20),
      'icon':          (214, 214, 220),
      'checker light': (206, 206, 206),
      'checker dark':  (156, 156, 156),
      'red':           (238, 98, 98),
      'orange':        (236, 162, 86),
      'yellow':        (230, 204, 110),
      'green':         (136, 200, 120),
      'cyan':          (98, 198, 212),
      'blue':          (112, 162, 240),
      'violet':        (178, 136, 232),
  }
  #  Which color of the theme each role of Qt's palette gets.
  __palette_roles__ = (
      (QPalette.ColorRole.Window, 'window'),
      (QPalette.ColorRole.WindowText, 'text'),
      (QPalette.ColorRole.Base, 'base'),
      (QPalette.ColorRole.AlternateBase, 'alternate'),
      (QPalette.ColorRole.ToolTipBase, 'base'),
      (QPalette.ColorRole.ToolTipText, 'text'),
      (QPalette.ColorRole.PlaceholderText, 'muted'),
      (QPalette.ColorRole.Text, 'text'),
      (QPalette.ColorRole.Button, 'button'),
      (QPalette.ColorRole.ButtonText, 'text'),
      (QPalette.ColorRole.BrightText, 'bright'),
      (QPalette.ColorRole.Highlight, 'highlight'),
      (QPalette.ColorRole.HighlightedText, 'bright'),
      (QPalette.ColorRole.Link, 'highlight'),
  )
  #  The colors made, by name and alpha; see 'getColor'.
  __made_colors__ = {}
  #  The roles whose text is dimmed where a widget is disabled.
  __dimmed_roles__ = (
      QPalette.ColorRole.WindowText,
      QPalette.ColorRole.Text,
      QPalette.ColorRole.ButtonText,
  )

  #  Fallback Variables

  #  Private Variables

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
