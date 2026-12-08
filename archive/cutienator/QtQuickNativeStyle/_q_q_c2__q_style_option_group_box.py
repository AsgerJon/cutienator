"""
QQC2::QStyleOptionGroupBox binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionGroupBox to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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
from . import QQC2


class QStyleOptionGroupBox(QQC2.QStyleOptionComplex):
  """
  The cute side of Qt's QQC2::QStyleOptionGroupBox: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionGroupBox.

  It is built on the cute 'QQC2::QStyleOptionComplex', as Qt's
  QQC2::QStyleOptionGroupBox is built on Qt's QQC2::QStyleOptionComplex, and
  has everything that class has.

  C++ hands a QQC2::QStyleOptionGroupBox around as a copy, so every C++
  QQC2::QStyleOptionGroupBox behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionGroupBox yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionGroupBox that Python can read are attributes, 6 in all:
  'features', 'text', 'textAlignment', 'textColor', 'lineWidth',
  'midLineWidth'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionGroupBox &QQC2::QStyleOptionGroupBox::operator=(const
    QStyleOptionGroupBox &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QQC2::QStyleOptionGroupBox::~QStyleOptionGroupBox()': the
    destructor: Python removes its C++ QQC2::QStyleOptionGroupBox by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionGroupBox is created at the first use, not by
    'QQC2::QStyleOptionGroupBox(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionGroupBox back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleOptionGroupBox.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionGroupBox, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionGroupBox::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](983046)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionGroupBox::StyleOptionVersion' of Qt, with the
    1 names Qt gives in it.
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
  __qt_class__ = 'QQC2::QStyleOptionGroupBox'

  #  What C++ makes a QQC2::QStyleOptionGroupBox of, unasked, where a
  #  QQC2::QStyleOptionGroupBox is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQC2::QStyleOptionGroupBox is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionGroupBox()'. Naming it makes this a value
  #  class: Python owns every C++ QQC2::QStyleOptionGroupBox behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC220QStyleOptionGroupBoxD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionGroupBox, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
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
  def _getFeatures(self) -> QQC2.QStyleOptionFrame.FrameFeatures:
    """
    Reads Qt's data member 'QQC2::QStyleOptionFrame::FrameFeatures
    QQC2::QStyleOptionGroupBox::features'.
    """
    #  reads the data member QStyleOptionFrame::FrameFeatures
    #      QQC2::QStyleOptionGroupBox::features
    return QQC2.QStyleOptionFrame.FrameFeatures(self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionGroupBox8features',
    ))

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QQC2::QStyleOptionGroupBox::text'.
    """
    #  reads the data member QString QQC2::QStyleOptionGroupBox::text
    return self.uglySide.call('ritual_get_4QQC220QStyleOptionGroupBox4text')

  @textAlignment.GET
  def _getTextAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment
    QQC2::QStyleOptionGroupBox::textAlignment'.
    """
    #  reads the data member Qt::Alignment
    #      QQC2::QStyleOptionGroupBox::textAlignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionGroupBox13textAlignment',
    ))

  @textColor.GET
  def _getTextColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQC2::QStyleOptionGroupBox::textColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionGroupBox. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QQC2::QStyleOptionGroupBox::textColor
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionGroupBox9textColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @lineWidth.GET
  def _getLineWidth(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionGroupBox::lineWidth'.
    """
    #  reads the data member int QQC2::QStyleOptionGroupBox::lineWidth
    return self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionGroupBox9lineWidth',
    )

  @midLineWidth.GET
  def _getMidLineWidth(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionGroupBox::midLineWidth'.
    """
    #  reads the data member int QQC2::QStyleOptionGroupBox::midLineWidth
    return self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionGroupBox12midLineWidth',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @features.SET
  def _setFeatures(
      self,
      value: QQC2.QStyleOptionFrame.FrameFeatures,
  ) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionFrame::FrameFeatures
    QQC2::QStyleOptionGroupBox::features'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQC2.QStyleOptionFrame.FrameFeatures):
      raise TypeException(
          'features', value, QQC2.QStyleOptionFrame.FrameFeatures)
    #  writes the data member QStyleOptionFrame::FrameFeatures
    #      QQC2::QStyleOptionGroupBox::features
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionGroupBox8features', value.value,
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQC2::QStyleOptionGroupBox::text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QQC2::QStyleOptionGroupBox::text
    self.uglySide.call('ritual_set_4QQC220QStyleOptionGroupBox4text', value)

  @textAlignment.SET
  def _setTextAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QQC2::QStyleOptionGroupBox::textAlignment'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('textAlignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment
    #      QQC2::QStyleOptionGroupBox::textAlignment
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionGroupBox13textAlignment', value.value,
    )

  @textColor.SET
  def _setTextColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQC2::QStyleOptionGroupBox::textColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('textColor', value, QColor)
    #  writes the data member QColor QQC2::QStyleOptionGroupBox::textColor
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionGroupBox9textColor',
        self._valueOf(value),
    )

  @lineWidth.SET
  def _setLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionGroupBox::lineWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineWidth', value, int)
    #  writes the data member int QQC2::QStyleOptionGroupBox::lineWidth
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionGroupBox9lineWidth', value,
    )

  @midLineWidth.SET
  def _setMidLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionGroupBox::midLineWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('midLineWidth', value, int)
    #  writes the data member int QQC2::QStyleOptionGroupBox::midLineWidth
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionGroupBox12midLineWidth', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionGroupBox:
    """
    Gives a new QQC2::QStyleOptionGroupBox made by Qt's copy constructor: a
    C++ QQC2::QStyleOptionGroupBox of its own, which Python owns, holding
    what this one holds.
    """
    return QStyleOptionGroupBox(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionGroupBox:
    """As '__copy__': C++ copies a QQC2::QStyleOptionGroupBox whole."""
    return QStyleOptionGroupBox(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionGroupBox::QStyleOptionGroupBox()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiongroupbox.html
    """
    #  QQC2::QStyleOptionGroupBox::QStyleOptionGroupBox()
    self._noteCreation(QStyleOptionGroupBox, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionGroupBoxC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionGroupBox) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionGroupBox::QStyleOptionGroupBox(const
    QStyleOptionGroupBox &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiongroupbox.html

    Parameters
    ----------

    other : QStyleOptionGroupBox
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionGroupBox,
      which stays Python's own.
    """
    #  QQC2::QStyleOptionGroupBox::QStyleOptionGroupBox(const
    #      QStyleOptionGroupBox &other)
    self._noteCreation(QStyleOptionGroupBox, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionGroupBoxC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionGroupBox::QStyleOptionGroupBox(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiongroupbox.html

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionGroupBox::QStyleOptionGroupBox(int version)
    self._noteCreation(QStyleOptionGroupBox, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionGroupBoxC1Ei',
        version,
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
