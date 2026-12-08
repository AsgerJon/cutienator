"""
QQC2::QStyleOptionComboBox binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionComboBox to be private: it declares the class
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
from . import QQC2


class QStyleOptionComboBox(QQC2.QStyleOptionComplex):
  """
  The cute side of Qt's QQC2::QStyleOptionComboBox: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionComboBox.

  It is built on the cute 'QQC2::QStyleOptionComplex', as Qt's
  QQC2::QStyleOptionComboBox is built on Qt's QQC2::QStyleOptionComplex, and
  has everything that class has.

  C++ hands a QQC2::QStyleOptionComboBox around as a copy, so every C++
  QQC2::QStyleOptionComboBox behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionComboBox yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionComboBox that Python can read are attributes, 6 in all:
  'editable', 'popupRect', 'frame', 'currentText', 'currentIcon', 'iconSize';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionComboBox &QQC2::QStyleOptionComboBox::operator=(const
    QStyleOptionComboBox &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QQC2::QStyleOptionComboBox::~QStyleOptionComboBox()': the
    destructor: Python removes its C++ QQC2::QStyleOptionComboBox by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionComboBox is created at the first use, not by
    'QQC2::QStyleOptionComboBox(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionComboBox back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleOptionComboBox.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionComboBox, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionComboBox::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](983044)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionComboBox::StyleOptionVersion' of Qt, with the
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
  __qt_class__ = 'QQC2::QStyleOptionComboBox'

  #  What C++ makes a QQC2::QStyleOptionComboBox of, unasked, where a
  #  QQC2::QStyleOptionComboBox is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQC2::QStyleOptionComboBox is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionComboBox()'. Naming it makes this a value
  #  class: Python owns every C++ QQC2::QStyleOptionComboBox behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC220QStyleOptionComboBoxD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionComboBox, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  editable = Field()
  popupRect = Field()
  frame = Field()
  currentText = Field()
  currentIcon = Field()
  iconSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @editable.GET
  def _getEditable(self) -> bool:
    """
    Reads Qt's data member 'bool QQC2::QStyleOptionComboBox::editable'.
    """
    #  reads the data member bool QQC2::QStyleOptionComboBox::editable
    return self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionComboBox8editable',
    )

  @popupRect.GET
  def _getPopupRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QQC2::QStyleOptionComboBox::popupRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionComboBox. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect QQC2::QStyleOptionComboBox::popupRect
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionComboBox9popupRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @frame.GET
  def _getFrame(self) -> bool:
    """
    Reads Qt's data member 'bool QQC2::QStyleOptionComboBox::frame'.
    """
    #  reads the data member bool QQC2::QStyleOptionComboBox::frame
    return self.uglySide.call('ritual_get_4QQC220QStyleOptionComboBox5frame')

  @currentText.GET
  def _getCurrentText(self) -> str:
    """
    Reads Qt's data member 'QString QQC2::QStyleOptionComboBox::currentText'.
    """
    #  reads the data member QString QQC2::QStyleOptionComboBox::currentText
    return self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionComboBox11currentText',
    )

  @currentIcon.GET
  def _getCurrentIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QQC2::QStyleOptionComboBox::currentIcon' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionComboBox. It keeps this object
    alive while it is held.
    """
    #  reads the data member QIcon QQC2::QStyleOptionComboBox::currentIcon
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionComboBox11currentIcon',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @iconSize.GET
  def _getIconSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQC2::QStyleOptionComboBox::iconSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionComboBox. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QQC2::QStyleOptionComboBox::iconSize
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionComboBox8iconSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @editable.SET
  def _setEditable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQC2::QStyleOptionComboBox::editable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('editable', value, bool)
    #  writes the data member bool QQC2::QStyleOptionComboBox::editable
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionComboBox8editable', value,
    )

  @popupRect.SET
  def _setPopupRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QQC2::QStyleOptionComboBox::popupRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('popupRect', value, QRect)
    #  writes the data member QRect QQC2::QStyleOptionComboBox::popupRect
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionComboBox9popupRect',
        self._valueOf(value),
    )

  @frame.SET
  def _setFrame(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQC2::QStyleOptionComboBox::frame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('frame', value, bool)
    #  writes the data member bool QQC2::QStyleOptionComboBox::frame
    self.uglySide.call('ritual_set_4QQC220QStyleOptionComboBox5frame', value)

  @currentText.SET
  def _setCurrentText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQC2::QStyleOptionComboBox::currentText'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('currentText', value, str)
    #  writes the data member QString QQC2::QStyleOptionComboBox::currentText
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionComboBox11currentText', value,
    )

  @currentIcon.SET
  def _setCurrentIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QQC2::QStyleOptionComboBox::currentIcon'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('currentIcon', value, QIcon)
    #  writes the data member QIcon QQC2::QStyleOptionComboBox::currentIcon
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionComboBox11currentIcon',
        self._valueOf(value),
    )

  @iconSize.SET
  def _setIconSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQC2::QStyleOptionComboBox::iconSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('iconSize', value, QSize)
    #  writes the data member QSize QQC2::QStyleOptionComboBox::iconSize
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionComboBox8iconSize',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionComboBox:
    """
    Gives a new QQC2::QStyleOptionComboBox made by Qt's copy constructor: a
    C++ QQC2::QStyleOptionComboBox of its own, which Python owns, holding
    what this one holds.
    """
    return QStyleOptionComboBox(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionComboBox:
    """As '__copy__': C++ copies a QQC2::QStyleOptionComboBox whole."""
    return QStyleOptionComboBox(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionComboBox::QStyleOptionComboBox()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptioncombobox.html
    """
    #  QQC2::QStyleOptionComboBox::QStyleOptionComboBox()
    self._noteCreation(QStyleOptionComboBox, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionComboBoxC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionComboBox) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionComboBox::QStyleOptionComboBox(const
    QStyleOptionComboBox &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptioncombobox.html

    Parameters
    ----------

    other : QStyleOptionComboBox
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionComboBox,
      which stays Python's own.
    """
    #  QQC2::QStyleOptionComboBox::QStyleOptionComboBox(const
    #      QStyleOptionComboBox &other)
    self._noteCreation(QStyleOptionComboBox, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionComboBoxC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionComboBox::QStyleOptionComboBox(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptioncombobox.html

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionComboBox::QStyleOptionComboBox(int version)
    self._noteCreation(QStyleOptionComboBox, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionComboBoxC1Ei',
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
