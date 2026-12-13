"""
QStyleOptionGroupBox binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from ..QtCore import Qt
from . import QStyleOptionComplex, QStyleOptionFrame


class QStyleOptionGroupBox(QStyleOptionComplex):
  """
  The cute side of Qt's QStyleOptionGroupBox: a plain Python object standing
  in front of one C++ QStyleOptionGroupBox.

  It is built on the cute 'QStyleOptionComplex', as Qt's QStyleOptionGroupBox
  is built on Qt's QStyleOptionComplex, and has everything that class has.

  C++ hands a QStyleOptionGroupBox around as a copy, so every C++
  QStyleOptionGroupBox behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionGroupBox yet. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QStyleOptionGroupBox
  that Python can read are attributes, 6 in all: 'features', 'text',
  'textAlignment', 'textColor', 'lineWidth', 'midLineWidth'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionGroupBox &QStyleOptionGroupBox::operator=(const
    QStyleOptionGroupBox &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionGroupBox::~QStyleOptionGroupBox()': the destructor:
    Python removes its C++ QStyleOptionGroupBox by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QStyleOptionGroupBox is created by 'QStyleOptionGroupBox(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionGroupBox back gives a copy the ritual
    made for Python, in a new cute QStyleOptionGroupBox.
  """

  #  The enums Qt writes inside QStyleOptionGroupBox, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionGroupBox::StyleOptionType' of Qt, with the 1 names
    Qt gives in it.
    """

    Type = Kee[int](983046)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionGroupBox::StyleOptionVersion' of Qt, with the 1
    names Qt gives in it.
    """

    Version = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStyleOptionGroupBox'

  #  What C++ makes a QStyleOptionGroupBox of, unasked, where a
  #  QStyleOptionGroupBox is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionGroupBox is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionGroupBox()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleOptionGroupBox behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QStyleOptionGroupBoxD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionGroupBox, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  features = Field()
  text = Field()
  textAlignment = Field()
  textColor = Field()
  lineWidth = Field()
  midLineWidth = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @features.GET
  def _getFeatures(self) -> QStyleOptionFrame.FrameFeatures:
    """
    Reads Qt's data member 'QStyleOptionFrame::FrameFeatures
    QStyleOptionGroupBox::features'.
    """
    #  reads the data member QStyleOptionFrame::FrameFeatures
    #      QStyleOptionGroupBox::features
    return QStyleOptionFrame.FrameFeatures(self.uglySide.call(
        'ritual_get_20QStyleOptionGroupBox8features',
    ))

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QStyleOptionGroupBox::text'.
    """
    #  reads the data member QString QStyleOptionGroupBox::text
    return self.uglySide.call('ritual_get_20QStyleOptionGroupBox4text')

  @textAlignment.GET
  def _getTextAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment
    QStyleOptionGroupBox::textAlignment'.
    """
    #  reads the data member Qt::Alignment
    #      QStyleOptionGroupBox::textAlignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_20QStyleOptionGroupBox13textAlignment',
    ))

  @textColor.GET
  def _getTextColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QStyleOptionGroupBox::textColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QStyleOptionGroupBox. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QStyleOptionGroupBox::textColor
    address = self.uglySide.call(
        'ritual_get_20QStyleOptionGroupBox9textColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @lineWidth.GET
  def _getLineWidth(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionGroupBox::lineWidth'.
    """
    #  reads the data member int QStyleOptionGroupBox::lineWidth
    return self.uglySide.call('ritual_get_20QStyleOptionGroupBox9lineWidth')

  @midLineWidth.GET
  def _getMidLineWidth(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionGroupBox::midLineWidth'.
    """
    #  reads the data member int QStyleOptionGroupBox::midLineWidth
    return self.uglySide.call(
        'ritual_get_20QStyleOptionGroupBox12midLineWidth',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @features.SET
  def _setFeatures(self, value: QStyleOptionFrame.FrameFeatures) -> None:
    """
    Writes Qt's data member 'QStyleOptionFrame::FrameFeatures
    QStyleOptionGroupBox::features'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionFrame.FrameFeatures):
      raise TypeException('features', value, QStyleOptionFrame.FrameFeatures)
    #  writes the data member QStyleOptionFrame::FrameFeatures
    #      QStyleOptionGroupBox::features
    self.uglySide.call(
        'ritual_set_20QStyleOptionGroupBox8features', value.value,
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QStyleOptionGroupBox::text'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QStyleOptionGroupBox::text
    self.uglySide.call('ritual_set_20QStyleOptionGroupBox4text', value)

  @textAlignment.SET
  def _setTextAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QStyleOptionGroupBox::textAlignment'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('textAlignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment
    #      QStyleOptionGroupBox::textAlignment
    self.uglySide.call(
        'ritual_set_20QStyleOptionGroupBox13textAlignment', value.value,
    )

  @textColor.SET
  def _setTextColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QStyleOptionGroupBox::textColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('textColor', value, QColor)
    #  writes the data member QColor QStyleOptionGroupBox::textColor
    self.uglySide.call(
        'ritual_set_20QStyleOptionGroupBox9textColor', self._valueOf(value),
    )

  @lineWidth.SET
  def _setLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionGroupBox::lineWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineWidth', value, int)
    #  writes the data member int QStyleOptionGroupBox::lineWidth
    self.uglySide.call('ritual_set_20QStyleOptionGroupBox9lineWidth', value)

  @midLineWidth.SET
  def _setMidLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionGroupBox::midLineWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('midLineWidth', value, int)
    #  writes the data member int QStyleOptionGroupBox::midLineWidth
    self.uglySide.call(
        'ritual_set_20QStyleOptionGroupBox12midLineWidth', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionGroupBox:
    """
    Gives a new QStyleOptionGroupBox made by Qt's copy constructor: a C++
    QStyleOptionGroupBox of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleOptionGroupBox(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionGroupBox:
    """As '__copy__': C++ copies a QStyleOptionGroupBox whole."""
    return QStyleOptionGroupBox(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionGroupBox::QStyleOptionGroupBox()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiongroupbox.html#QStyleOptionGroupBox
    """
    #  QStyleOptionGroupBox::QStyleOptionGroupBox()
    self._noteCreation(QStyleOptionGroupBox, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionGroupBoxC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionGroupBox) -> None:
    """
    Calls Qt's 'QStyleOptionGroupBox::QStyleOptionGroupBox(const
    QStyleOptionGroupBox &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiongroupbox.html#QStyleOptionGroupBox

    Parameters
    ----------

    other : QStyleOptionGroupBox
      Passed on as a value: Qt reads the C++ QStyleOptionGroupBox, which
      stays Python's own.
    """
    #  QStyleOptionGroupBox::QStyleOptionGroupBox(const QStyleOptionGroupBox
    #      &other)
    self._noteCreation(QStyleOptionGroupBox, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionGroupBoxC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionGroupBox::QStyleOptionGroupBox(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiongroupbox.html#QStyleOptionGroupBox

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionGroupBox::QStyleOptionGroupBox(int version)
    self._noteCreation(QStyleOptionGroupBox, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionGroupBoxC1Ei', version,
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
