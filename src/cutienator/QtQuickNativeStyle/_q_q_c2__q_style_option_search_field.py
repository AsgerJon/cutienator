"""
QQC2::QStyleOptionSearchField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionSearchField to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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


class QStyleOptionSearchField(QQC2.QStyleOptionComplex):
  """
  The cute side of Qt's QQC2::QStyleOptionSearchField: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionSearchField.

  It is built on the cute 'QQC2::QStyleOptionComplex', as Qt's
  QQC2::QStyleOptionSearchField is built on Qt's QQC2::QStyleOptionComplex,
  and has everything that class has.

  C++ hands a QQC2::QStyleOptionSearchField around as a copy, so every C++
  QQC2::QStyleOptionSearchField behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionSearchField yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionSearchField that Python can read are attributes, 5 in
  all: 'popupRect', 'frame', 'text', 'currentIcon', 'iconSize'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionSearchField
    &QQC2::QStyleOptionSearchField::operator=(const QStyleOptionSearchField
    &a0)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QQC2::QStyleOptionSearchField::~QStyleOptionSearchField()': the
    destructor: Python removes its C++ QQC2::QStyleOptionSearchField by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionSearchField is created at the first use, not by
    'QQC2::QStyleOptionSearchField(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionSearchField back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleOptionSearchField.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionSearchField, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionSearchField::StyleOptionType' of Qt, with the
    1 names Qt gives in it.
    """

    Type = Kee[int](983048)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionSearchField::StyleOptionVersion' of Qt, with
    the 1 names Qt gives in it.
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
  __qt_class__ = 'QQC2::QStyleOptionSearchField'

  #  What C++ makes a QQC2::QStyleOptionSearchField of, unasked, where a
  #  QQC2::QStyleOptionSearchField is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQC2::QStyleOptionSearchField is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionSearchField()'. Naming it makes this a value
  #  class: Python owns every C++ QQC2::QStyleOptionSearchField behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC223QStyleOptionSearchFieldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionSearchField, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  popupRect = Field()
  frame = Field()
  text = Field()
  currentIcon = Field()
  iconSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @popupRect.GET
  def _getPopupRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QQC2::QStyleOptionSearchField::popupRect'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionSearchField. It keeps this
    object alive while it is held.
    """
    #  reads the data member QRect QQC2::QStyleOptionSearchField::popupRect
    address = self.uglySide.call(
        'ritual_get_4QQC223QStyleOptionSearchField9popupRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @frame.GET
  def _getFrame(self) -> bool:
    """
    Reads Qt's data member 'bool QQC2::QStyleOptionSearchField::frame'.
    """
    #  reads the data member bool QQC2::QStyleOptionSearchField::frame
    return self.uglySide.call(
        'ritual_get_4QQC223QStyleOptionSearchField5frame',
    )

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QQC2::QStyleOptionSearchField::text'.
    """
    #  reads the data member QString QQC2::QStyleOptionSearchField::text
    return self.uglySide.call(
        'ritual_get_4QQC223QStyleOptionSearchField4text',
    )

  @currentIcon.GET
  def _getCurrentIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QQC2::QStyleOptionSearchField::currentIcon'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionSearchField. It keeps this
    object alive while it is held.
    """
    #  reads the data member QIcon QQC2::QStyleOptionSearchField::currentIcon
    address = self.uglySide.call(
        'ritual_get_4QQC223QStyleOptionSearchField11currentIcon',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @iconSize.GET
  def _getIconSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQC2::QStyleOptionSearchField::iconSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionSearchField. It keeps this
    object alive while it is held.
    """
    #  reads the data member QSize QQC2::QStyleOptionSearchField::iconSize
    address = self.uglySide.call(
        'ritual_get_4QQC223QStyleOptionSearchField8iconSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @popupRect.SET
  def _setPopupRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QQC2::QStyleOptionSearchField::popupRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('popupRect', value, QRect)
    #  writes the data member QRect QQC2::QStyleOptionSearchField::popupRect
    self.uglySide.call(
        'ritual_set_4QQC223QStyleOptionSearchField9popupRect',
        self._valueOf(value),
    )

  @frame.SET
  def _setFrame(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQC2::QStyleOptionSearchField::frame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('frame', value, bool)
    #  writes the data member bool QQC2::QStyleOptionSearchField::frame
    self.uglySide.call(
        'ritual_set_4QQC223QStyleOptionSearchField5frame', value,
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQC2::QStyleOptionSearchField::text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QQC2::QStyleOptionSearchField::text
    self.uglySide.call(
        'ritual_set_4QQC223QStyleOptionSearchField4text', value,
    )

  @currentIcon.SET
  def _setCurrentIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon
    QQC2::QStyleOptionSearchField::currentIcon'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('currentIcon', value, QIcon)
    #  writes the data member QIcon
    #      QQC2::QStyleOptionSearchField::currentIcon
    self.uglySide.call(
        'ritual_set_4QQC223QStyleOptionSearchField11currentIcon',
        self._valueOf(value),
    )

  @iconSize.SET
  def _setIconSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQC2::QStyleOptionSearchField::iconSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('iconSize', value, QSize)
    #  writes the data member QSize QQC2::QStyleOptionSearchField::iconSize
    self.uglySide.call(
        'ritual_set_4QQC223QStyleOptionSearchField8iconSize',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionSearchField:
    """
    Gives a new QQC2::QStyleOptionSearchField made by Qt's copy constructor:
    a C++ QQC2::QStyleOptionSearchField of its own, which Python owns,
    holding what this one holds.
    """
    return QStyleOptionSearchField(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionSearchField:
    """As '__copy__': C++ copies a QQC2::QStyleOptionSearchField whole."""
    return QStyleOptionSearchField(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionSearchField::QStyleOptionSearchField()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionsearchfield.html
    """
    #  QQC2::QStyleOptionSearchField::QStyleOptionSearchField()
    self._noteCreation(QStyleOptionSearchField, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC223QStyleOptionSearchFieldC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionSearchField) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionSearchField::QStyleOptionSearchField(const
    QStyleOptionSearchField &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionsearchfield.html

    Parameters
    ----------

    other : QStyleOptionSearchField
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionSearchField,
      which stays Python's own.
    """
    #  QQC2::QStyleOptionSearchField::QStyleOptionSearchField(const
    #      QStyleOptionSearchField &other)
    self._noteCreation(QStyleOptionSearchField, lambda: Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC223QStyleOptionSearchFieldC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionSearchField::QStyleOptionSearchField(int version)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionsearchfield.html

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionSearchField::QStyleOptionSearchField(int version)
    self._noteCreation(QStyleOptionSearchField, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC223QStyleOptionSearchFieldC1Ei',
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
