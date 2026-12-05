"""
QQC2::QStyleOptionHeader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionHeader to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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


class QStyleOptionHeader(QQC2.QStyleOption):
  """
  The cute side of Qt's QQC2::QStyleOptionHeader: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionHeader.

  It is built on the cute 'QQC2::QStyleOption', as Qt's
  QQC2::QStyleOptionHeader is built on Qt's QQC2::QStyleOption, and has
  everything that class has.

  C++ hands a QQC2::QStyleOptionHeader around as a copy, so every C++
  QQC2::QStyleOptionHeader behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionHeader yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionHeader that Python can read are attributes, 9 in all:
  'section', 'text', 'textAlignment', 'icon', 'iconAlignment', 'position',
  'selectedPosition', 'sortIndicator', 'orientation'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionHeader &QQC2::QStyleOptionHeader::operator=(const
    QStyleOptionHeader &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QQC2::QStyleOptionHeader::~QStyleOptionHeader()': the destructor:
    Python removes its C++ QQC2::QStyleOptionHeader by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionHeader is created at the first use, not by
    'QQC2::QStyleOptionHeader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionHeader back gives a copy the ritual
    made for Python, in a new cute QQC2::QStyleOptionHeader.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionHeader, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class SectionPosition(CuteNum):
    """
    The enum 'QQC2::QStyleOptionHeader::SectionPosition' of Qt, with the 4
    names Qt gives in it.
    """

    Beginning = Kee[int](0)
    Middle = Kee[int](1)
    End = Kee[int](2)
    OnlyOneSection = Kee[int](3)

  class SelectedPosition(CuteNum):
    """
    The enum 'QQC2::QStyleOptionHeader::SelectedPosition' of Qt, with the 4
    names Qt gives in it.
    """

    NotAdjacent = Kee[int](0)
    NextIsSelected = Kee[int](1)
    PreviousIsSelected = Kee[int](2)
    NextAndPreviousAreSelected = Kee[int](3)

  class SortIndicator(CuteNum):
    """
    The enum 'QQC2::QStyleOptionHeader::SortIndicator' of Qt, with the 3
    names Qt gives in it.
    """

    NULL = Kee[int](0)
    SortUp = Kee[int](1)
    SortDown = Kee[int](2)

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionHeader::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](8)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionHeader::StyleOptionVersion' of Qt, with the 1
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
  __qt_class__ = 'QQC2::QStyleOptionHeader'

  #  What C++ makes a QQC2::QStyleOptionHeader of, unasked, where a
  #  QQC2::QStyleOptionHeader is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQC2::QStyleOptionHeader is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionHeader()'. Naming it makes this a value class:
  #  Python owns every C++ QQC2::QStyleOptionHeader behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC218QStyleOptionHeaderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionHeader, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  section = Field()
  text = Field()
  textAlignment = Field()
  icon = Field()
  iconAlignment = Field()
  position = Field()
  selectedPosition = Field()
  sortIndicator = Field()
  orientation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @section.GET
  def _getSection(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionHeader::section'.
    """
    #  reads the data member int QQC2::QStyleOptionHeader::section
    return self.uglySide.call('ritual_get_4QQC218QStyleOptionHeader7section')

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QQC2::QStyleOptionHeader::text'.
    """
    #  reads the data member QString QQC2::QStyleOptionHeader::text
    return self.uglySide.call('ritual_get_4QQC218QStyleOptionHeader4text')

  @textAlignment.GET
  def _getTextAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment
    QQC2::QStyleOptionHeader::textAlignment'.
    """
    #  reads the data member Qt::Alignment
    #      QQC2::QStyleOptionHeader::textAlignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionHeader13textAlignment',
    ))

  @icon.GET
  def _getIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QQC2::QStyleOptionHeader::icon' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQC2::QStyleOptionHeader. It keeps this object alive while
    it is held.
    """
    #  reads the data member QIcon QQC2::QStyleOptionHeader::icon
    address = self.uglySide.call('ritual_get_4QQC218QStyleOptionHeader4icon')
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @iconAlignment.GET
  def _getIconAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment
    QQC2::QStyleOptionHeader::iconAlignment'.
    """
    #  reads the data member Qt::Alignment
    #      QQC2::QStyleOptionHeader::iconAlignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionHeader13iconAlignment',
    ))

  @position.GET
  def _getPosition(self) -> SectionPosition:
    """
    Reads Qt's data member 'QQC2::QStyleOptionHeader::SectionPosition
    QQC2::QStyleOptionHeader::position'.
    """
    #  reads the data member SectionPosition
    #      QQC2::QStyleOptionHeader::position
    return QStyleOptionHeader.SectionPosition(self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionHeader8position',
    ))

  @selectedPosition.GET
  def _getSelectedPosition(self) -> SelectedPosition:
    """
    Reads Qt's data member 'QQC2::QStyleOptionHeader::SelectedPosition
    QQC2::QStyleOptionHeader::selectedPosition'.
    """
    #  reads the data member SelectedPosition
    #      QQC2::QStyleOptionHeader::selectedPosition
    return QStyleOptionHeader.SelectedPosition(self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionHeader16selectedPosition',
    ))

  @sortIndicator.GET
  def _getSortIndicator(self) -> SortIndicator:
    """
    Reads Qt's data member 'QQC2::QStyleOptionHeader::SortIndicator
    QQC2::QStyleOptionHeader::sortIndicator'.
    """
    #  reads the data member SortIndicator
    #      QQC2::QStyleOptionHeader::sortIndicator
    return QStyleOptionHeader.SortIndicator(self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionHeader13sortIndicator',
    ))

  @orientation.GET
  def _getOrientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation
    QQC2::QStyleOptionHeader::orientation'.
    """
    #  reads the data member Qt::Orientation
    #      QQC2::QStyleOptionHeader::orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionHeader11orientation',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @section.SET
  def _setSection(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionHeader::section'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('section', value, int)
    #  writes the data member int QQC2::QStyleOptionHeader::section
    self.uglySide.call('ritual_set_4QQC218QStyleOptionHeader7section', value)

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQC2::QStyleOptionHeader::text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QQC2::QStyleOptionHeader::text
    self.uglySide.call('ritual_set_4QQC218QStyleOptionHeader4text', value)

  @textAlignment.SET
  def _setTextAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QQC2::QStyleOptionHeader::textAlignment'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('textAlignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment
    #      QQC2::QStyleOptionHeader::textAlignment
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionHeader13textAlignment', value.value,
    )

  @icon.SET
  def _setIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QQC2::QStyleOptionHeader::icon'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('icon', value, QIcon)
    #  writes the data member QIcon QQC2::QStyleOptionHeader::icon
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionHeader4icon', self._valueOf(value),
    )

  @iconAlignment.SET
  def _setIconAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QQC2::QStyleOptionHeader::iconAlignment'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('iconAlignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment
    #      QQC2::QStyleOptionHeader::iconAlignment
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionHeader13iconAlignment', value.value,
    )

  @position.SET
  def _setPosition(self, value: SectionPosition) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionHeader::SectionPosition
    QQC2::QStyleOptionHeader::position'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionHeader.SectionPosition):
      raise TypeException(
          'position', value, QStyleOptionHeader.SectionPosition)
    #  writes the data member SectionPosition
    #      QQC2::QStyleOptionHeader::position
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionHeader8position', value.value,
    )

  @selectedPosition.SET
  def _setSelectedPosition(self, value: SelectedPosition) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionHeader::SelectedPosition
    QQC2::QStyleOptionHeader::selectedPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionHeader.SelectedPosition):
      raise TypeException(
          'selectedPosition', value, QStyleOptionHeader.SelectedPosition)
    #  writes the data member SelectedPosition
    #      QQC2::QStyleOptionHeader::selectedPosition
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionHeader16selectedPosition',
        value.value,
    )

  @sortIndicator.SET
  def _setSortIndicator(self, value: SortIndicator) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionHeader::SortIndicator
    QQC2::QStyleOptionHeader::sortIndicator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionHeader.SortIndicator):
      raise TypeException(
          'sortIndicator', value, QStyleOptionHeader.SortIndicator)
    #  writes the data member SortIndicator
    #      QQC2::QStyleOptionHeader::sortIndicator
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionHeader13sortIndicator', value.value,
    )

  @orientation.SET
  def _setOrientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    QQC2::QStyleOptionHeader::orientation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation
    #      QQC2::QStyleOptionHeader::orientation
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionHeader11orientation', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionHeader:
    """
    Gives a new QQC2::QStyleOptionHeader made by Qt's copy constructor: a C++
    QQC2::QStyleOptionHeader of its own, which Python owns, holding what this
    one holds.
    """
    return QStyleOptionHeader(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionHeader:
    """As '__copy__': C++ copies a QQC2::QStyleOptionHeader whole."""
    return QStyleOptionHeader(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionHeader::QStyleOptionHeader()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionheader.html#QStyleOptionHeader
    """
    #  QQC2::QStyleOptionHeader::QStyleOptionHeader()
    self._noteCreation(QStyleOptionHeader, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC218QStyleOptionHeaderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionHeader) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionHeader::QStyleOptionHeader(const QStyleOptionHeader
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionheader.html#QStyleOptionHeader

    Parameters
    ----------

    other : QStyleOptionHeader
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionHeader, which
      stays Python's own.
    """
    #  QQC2::QStyleOptionHeader::QStyleOptionHeader(const QStyleOptionHeader
    #      &other)
    self._noteCreation(QStyleOptionHeader, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC218QStyleOptionHeaderC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionHeader::QStyleOptionHeader(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionheader.html#QStyleOptionHeader

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionHeader::QStyleOptionHeader(int version)
    self._noteCreation(QStyleOptionHeader, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC218QStyleOptionHeaderC1Ei',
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
