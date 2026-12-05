"""
qdesigner_internal::CssHighlightColors binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/csshighlighter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::CssHighlightColors to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class CssHighlightColors(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's qdesigner_internal::CssHighlightColors: a plain
  Python object standing in front of one C++
  qdesigner_internal::CssHighlightColors.

  C++ hands a qdesigner_internal::CssHighlightColors around as a copy, so
  every C++ qdesigner_internal::CssHighlightColors behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's qdesigner_internal::CssHighlightColors yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  qdesigner_internal::CssHighlightColors that Python can read are attributes,
  7 in all: 'selector', 'property', 'value', 'pseudo1', 'pseudo2', 'quote',
  'comment'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::CssHighlightColors::~CssHighlightColors()': the
    destructor: Python removes its C++ qdesigner_internal::CssHighlightColors
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ qdesigner_internal::CssHighlightColors is created at the first
    use, not by 'qdesigner_internal::CssHighlightColors(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qdesigner_internal::CssHighlightColors back gives a
    copy the ritual made for Python, in a new cute
    qdesigner_internal::CssHighlightColors.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::CssHighlightColors'

  #  Qt's '~qdesigner_internal::CssHighlightColors()'. Naming it makes this a
  #  value class: Python owns every C++
  #  qdesigner_internal::CssHighlightColors behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN18qdesigner_internal18CssHighlightColorsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::CssHighlightColors, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  selector = Field()
  property = Field()
  value = Field()
  pseudo1 = Field()
  pseudo2 = Field()
  quote = Field()
  comment = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @selector.GET
  def _getSelector(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    qdesigner_internal::CssHighlightColors::selector' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::CssHighlightColors. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor
    #      qdesigner_internal::CssHighlightColors::selector
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18CssHighlightColors8selector',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @property.GET
  def _getProperty(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    qdesigner_internal::CssHighlightColors::property' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::CssHighlightColors. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor
    #      qdesigner_internal::CssHighlightColors::property
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18CssHighlightColors8property',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @value.GET
  def _getValue(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    qdesigner_internal::CssHighlightColors::value' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::CssHighlightColors. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor
    #      qdesigner_internal::CssHighlightColors::value
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18CssHighlightColors5value',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @pseudo1.GET
  def _getPseudo1(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    qdesigner_internal::CssHighlightColors::pseudo1' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::CssHighlightColors. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor
    #      qdesigner_internal::CssHighlightColors::pseudo1
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18CssHighlightColors7pseudo1',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @pseudo2.GET
  def _getPseudo2(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    qdesigner_internal::CssHighlightColors::pseudo2' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::CssHighlightColors. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor
    #      qdesigner_internal::CssHighlightColors::pseudo2
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18CssHighlightColors7pseudo2',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @quote.GET
  def _getQuote(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    qdesigner_internal::CssHighlightColors::quote' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::CssHighlightColors. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor
    #      qdesigner_internal::CssHighlightColors::quote
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18CssHighlightColors5quote',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @comment.GET
  def _getComment(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    qdesigner_internal::CssHighlightColors::comment' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::CssHighlightColors. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor
    #      qdesigner_internal::CssHighlightColors::comment
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18CssHighlightColors7comment',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @selector.SET
  def _setSelector(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    qdesigner_internal::CssHighlightColors::selector'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('selector', value, QColor)
    #  writes the data member QColor
    #      qdesigner_internal::CssHighlightColors::selector
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18CssHighlightColors8selector',
        self._valueOf(value),
    )

  @property.SET
  def _setProperty(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    qdesigner_internal::CssHighlightColors::property'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('property', value, QColor)
    #  writes the data member QColor
    #      qdesigner_internal::CssHighlightColors::property
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18CssHighlightColors8property',
        self._valueOf(value),
    )

  @value.SET
  def _setValue(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    qdesigner_internal::CssHighlightColors::value'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('value', value, QColor)
    #  writes the data member QColor
    #      qdesigner_internal::CssHighlightColors::value
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18CssHighlightColors5value',
        self._valueOf(value),
    )

  @pseudo1.SET
  def _setPseudo1(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    qdesigner_internal::CssHighlightColors::pseudo1'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('pseudo1', value, QColor)
    #  writes the data member QColor
    #      qdesigner_internal::CssHighlightColors::pseudo1
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18CssHighlightColors7pseudo1',
        self._valueOf(value),
    )

  @pseudo2.SET
  def _setPseudo2(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    qdesigner_internal::CssHighlightColors::pseudo2'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('pseudo2', value, QColor)
    #  writes the data member QColor
    #      qdesigner_internal::CssHighlightColors::pseudo2
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18CssHighlightColors7pseudo2',
        self._valueOf(value),
    )

  @quote.SET
  def _setQuote(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    qdesigner_internal::CssHighlightColors::quote'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('quote', value, QColor)
    #  writes the data member QColor
    #      qdesigner_internal::CssHighlightColors::quote
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18CssHighlightColors5quote',
        self._valueOf(value),
    )

  @comment.SET
  def _setComment(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    qdesigner_internal::CssHighlightColors::comment'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('comment', value, QColor)
    #  writes the data member QColor
    #      qdesigner_internal::CssHighlightColors::comment
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18CssHighlightColors7comment',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CssHighlightColors:
    """
    Gives a new qdesigner_internal::CssHighlightColors made by Qt's copy
    constructor: a C++ qdesigner_internal::CssHighlightColors of its own,
    which Python owns, holding what this one holds.
    """
    return CssHighlightColors(self)

  def __deepcopy__(self, memo: dict) -> CssHighlightColors:
    """As '__copy__': C++ copies a qdesigner_internal::CssHighlightColors whole."""
    return CssHighlightColors(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::CssHighlightColors::CssHighlightColors()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-csshighlightcolors.html
    """
    #  qdesigner_internal::CssHighlightColors::CssHighlightColors()
    self._noteCreation(CssHighlightColors, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal18CssHighlightColorsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CssHighlightColors) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::CssHighlightColors::CssHighlightColors(const
    qdesigner_internal::CssHighlightColors &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-csshighlightcolors.html

    Parameters
    ----------

    other : CssHighlightColors
      Passed on as a value: Qt reads the C++
      qdesigner_internal::CssHighlightColors, which stays Python's own.
    """
    #  qdesigner_internal::CssHighlightColors::CssHighlightColors(const
    #      qdesigner_internal::CssHighlightColors &other)
    self._noteCreation(CssHighlightColors, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal18CssHighlightColorsC1ERKS0_',
        self._valueOf(other),
    ))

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
