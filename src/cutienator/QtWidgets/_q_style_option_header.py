"""
QStyleOptionHeader binding of the Qt C++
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
from . import QStyleOption


class QStyleOptionHeader(QStyleOption):
  """
  The cute side of Qt's QStyleOptionHeader: a plain Python object standing in
  front of one C++ QStyleOptionHeader.

  It is built on the cute 'QStyleOption', as Qt's QStyleOptionHeader is built
  on Qt's QStyleOption, and has everything that class has.

  C++ hands a QStyleOptionHeader around as a copy, so every C++
  QStyleOptionHeader behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionHeader yet. It can be made from Python, in
  3 ways; see '__init__'. The data members of Qt's QStyleOptionHeader that
  Python can read are attributes, 9 in all: 'section', 'text',
  'textAlignment', 'icon', 'iconAlignment', 'position', 'selectedPosition',
  'sortIndicator', 'orientation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionHeader &QStyleOptionHeader::operator=(const
    QStyleOptionHeader &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionHeader::~QStyleOptionHeader()': the destructor: Python
    removes its C++ QStyleOptionHeader by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QStyleOptionHeader is created by 'QStyleOptionHeader(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionHeader back gives a copy the ritual made
    for Python, in a new cute QStyleOptionHeader.
  """

  #  The enums Qt writes inside QStyleOptionHeader, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class SectionPosition(CuteNum):
    """
    The enum 'QStyleOptionHeader::SectionPosition' of Qt, with the 4 names Qt
    gives in it.
    """

    Beginning = Kee[int](0)
    Middle = Kee[int](1)
    End = Kee[int](2)
    OnlyOneSection = Kee[int](3)

  class SelectedPosition(CuteNum):
    """
    The enum 'QStyleOptionHeader::SelectedPosition' of Qt, with the 4 names
    Qt gives in it.
    """

    NotAdjacent = Kee[int](0)
    NextIsSelected = Kee[int](1)
    PreviousIsSelected = Kee[int](2)
    NextAndPreviousAreSelected = Kee[int](3)

  class SortIndicator(CuteNum):
    """
    The enum 'QStyleOptionHeader::SortIndicator' of Qt, with the 3 names Qt
    gives in it.
    """

    NULL = Kee[int](0)
    SortUp = Kee[int](1)
    SortDown = Kee[int](2)

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionHeader::StyleOptionType' of Qt, with the 1 names Qt
    gives in it.
    """

    Type = Kee[int](8)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionHeader::StyleOptionVersion' of Qt, with the 1 names
    Qt gives in it.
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
  __qt_class__ = 'QStyleOptionHeader'

  #  What C++ makes a QStyleOptionHeader of, unasked, where a
  #  QStyleOptionHeader is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionHeader is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionHeader()'. Naming it makes this a value class: Python
  #  owns every C++ QStyleOptionHeader behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QStyleOptionHeaderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionHeader, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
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
    Reads Qt's data member 'int QStyleOptionHeader::section'.
    """
    #  reads the data member int QStyleOptionHeader::section
    return self.uglySide.call('ritual_get_18QStyleOptionHeader7section')

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QStyleOptionHeader::text'.
    """
    #  reads the data member QString QStyleOptionHeader::text
    return self.uglySide.call('ritual_get_18QStyleOptionHeader4text')

  @textAlignment.GET
  def _getTextAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment QStyleOptionHeader::textAlignment'.
    """
    #  reads the data member Qt::Alignment QStyleOptionHeader::textAlignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_18QStyleOptionHeader13textAlignment',
    ))

  @icon.GET
  def _getIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QStyleOptionHeader::icon' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QStyleOptionHeader. It keeps this object alive while it is held.
    """
    #  reads the data member QIcon QStyleOptionHeader::icon
    address = self.uglySide.call('ritual_get_18QStyleOptionHeader4icon')
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @iconAlignment.GET
  def _getIconAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment QStyleOptionHeader::iconAlignment'.
    """
    #  reads the data member Qt::Alignment QStyleOptionHeader::iconAlignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_18QStyleOptionHeader13iconAlignment',
    ))

  @position.GET
  def _getPosition(self) -> SectionPosition:
    """
    Reads Qt's data member 'QStyleOptionHeader::SectionPosition
    QStyleOptionHeader::position'.
    """
    #  reads the data member SectionPosition QStyleOptionHeader::position
    return QStyleOptionHeader.SectionPosition(self.uglySide.call(
        'ritual_get_18QStyleOptionHeader8position',
    ))

  @selectedPosition.GET
  def _getSelectedPosition(self) -> SelectedPosition:
    """
    Reads Qt's data member 'QStyleOptionHeader::SelectedPosition
    QStyleOptionHeader::selectedPosition'.
    """
    #  reads the data member SelectedPosition
    #      QStyleOptionHeader::selectedPosition
    return QStyleOptionHeader.SelectedPosition(self.uglySide.call(
        'ritual_get_18QStyleOptionHeader16selectedPosition',
    ))

  @sortIndicator.GET
  def _getSortIndicator(self) -> SortIndicator:
    """
    Reads Qt's data member 'QStyleOptionHeader::SortIndicator
    QStyleOptionHeader::sortIndicator'.
    """
    #  reads the data member SortIndicator QStyleOptionHeader::sortIndicator
    return QStyleOptionHeader.SortIndicator(self.uglySide.call(
        'ritual_get_18QStyleOptionHeader13sortIndicator',
    ))

  @orientation.GET
  def _getOrientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation QStyleOptionHeader::orientation'.
    """
    #  reads the data member Qt::Orientation QStyleOptionHeader::orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_18QStyleOptionHeader11orientation',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @section.SET
  def _setSection(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionHeader::section'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('section', value, int)
    #  writes the data member int QStyleOptionHeader::section
    self.uglySide.call('ritual_set_18QStyleOptionHeader7section', value)

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QStyleOptionHeader::text'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QStyleOptionHeader::text
    self.uglySide.call('ritual_set_18QStyleOptionHeader4text', value)

  @textAlignment.SET
  def _setTextAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QStyleOptionHeader::textAlignment'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('textAlignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment QStyleOptionHeader::textAlignment
    self.uglySide.call(
        'ritual_set_18QStyleOptionHeader13textAlignment', value.value,
    )

  @icon.SET
  def _setIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QStyleOptionHeader::icon'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('icon', value, QIcon)
    #  writes the data member QIcon QStyleOptionHeader::icon
    self.uglySide.call(
        'ritual_set_18QStyleOptionHeader4icon', self._valueOf(value),
    )

  @iconAlignment.SET
  def _setIconAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QStyleOptionHeader::iconAlignment'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('iconAlignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment QStyleOptionHeader::iconAlignment
    self.uglySide.call(
        'ritual_set_18QStyleOptionHeader13iconAlignment', value.value,
    )

  @position.SET
  def _setPosition(self, value: SectionPosition) -> None:
    """
    Writes Qt's data member 'QStyleOptionHeader::SectionPosition
    QStyleOptionHeader::position'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionHeader.SectionPosition):
      raise TypeException(
          'position', value, QStyleOptionHeader.SectionPosition)
    #  writes the data member SectionPosition QStyleOptionHeader::position
    self.uglySide.call(
        'ritual_set_18QStyleOptionHeader8position', value.value,
    )

  @selectedPosition.SET
  def _setSelectedPosition(self, value: SelectedPosition) -> None:
    """
    Writes Qt's data member 'QStyleOptionHeader::SelectedPosition
    QStyleOptionHeader::selectedPosition'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionHeader.SelectedPosition):
      raise TypeException(
          'selectedPosition', value, QStyleOptionHeader.SelectedPosition)
    #  writes the data member SelectedPosition
    #      QStyleOptionHeader::selectedPosition
    self.uglySide.call(
        'ritual_set_18QStyleOptionHeader16selectedPosition', value.value,
    )

  @sortIndicator.SET
  def _setSortIndicator(self, value: SortIndicator) -> None:
    """
    Writes Qt's data member 'QStyleOptionHeader::SortIndicator
    QStyleOptionHeader::sortIndicator'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionHeader.SortIndicator):
      raise TypeException(
          'sortIndicator', value, QStyleOptionHeader.SortIndicator)
    #  writes the data member SortIndicator QStyleOptionHeader::sortIndicator
    self.uglySide.call(
        'ritual_set_18QStyleOptionHeader13sortIndicator', value.value,
    )

  @orientation.SET
  def _setOrientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    QStyleOptionHeader::orientation'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation QStyleOptionHeader::orientation
    self.uglySide.call(
        'ritual_set_18QStyleOptionHeader11orientation', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionHeader:
    """
    Gives a new QStyleOptionHeader made by Qt's copy constructor: a C++
    QStyleOptionHeader of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleOptionHeader(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionHeader:
    """As '__copy__': C++ copies a QStyleOptionHeader whole."""
    return QStyleOptionHeader(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionHeader::QStyleOptionHeader()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionheader.html#QStyleOptionHeader
    """
    #  QStyleOptionHeader::QStyleOptionHeader()
    self._noteCreation(QStyleOptionHeader, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QStyleOptionHeaderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionHeader) -> None:
    """
    Calls Qt's 'QStyleOptionHeader::QStyleOptionHeader(const
    QStyleOptionHeader &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionheader.html#QStyleOptionHeader

    Parameters
    ----------

    other : QStyleOptionHeader
      Passed on as a value: Qt reads the C++ QStyleOptionHeader, which stays
      Python's own.
    """
    #  QStyleOptionHeader::QStyleOptionHeader(const QStyleOptionHeader
    #      &other)
    self._noteCreation(QStyleOptionHeader, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QStyleOptionHeaderC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionHeader::QStyleOptionHeader(int version)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionheader.html#QStyleOptionHeader

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionHeader::QStyleOptionHeader(int version)
    self._noteCreation(QStyleOptionHeader, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QStyleOptionHeaderC1Ei', version,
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
