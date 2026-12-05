"""
QScreenData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qscreen_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QScreenData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScreenData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScreenData: a plain Python object standing in front
  of one C++ QScreenData.

  C++ hands a QScreenData around as a copy, so every C++ QScreenData behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QScreenData yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QScreenData that Python can read
  are attributes, 6 in all: 'platformScreen', 'orientation',
  'primaryOrientation', 'geometry', 'availableGeometry', 'refreshRate'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScreenData::~QScreenData()': the destructor: Python removes its
    C++ QScreenData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QScreenData is created at the first use, not by
    'QScreenData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScreenData back gives a copy the ritual made for
    Python, in a new cute QScreenData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScreenData'

  #  Qt's '~QScreenData()'. Naming it makes this a value class: Python owns
  #  every C++ QScreenData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QScreenDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScreenData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  platformScreen = Field()
  orientation = Field()
  primaryOrientation = Field()
  geometry = Field()
  availableGeometry = Field()
  refreshRate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @platformScreen.GET
  def _getPlatformScreen(self) -> Optional[QPlatformScreen]:
    """
    Reads Qt's data member 'QPlatformScreen * QScreenData::platformScreen'.
    """
    #  reads the data member QPlatformScreen * QScreenData::platformScreen
    address = self._callAs(
        'QScreenData', 'ritual_get_11QScreenData14platformScreen',
    )
    from . import QPlatformScreen
    return QPlatformScreen._cuteAt(address)

  @orientation.GET
  def _getOrientation(self) -> Qt.ScreenOrientation:
    """
    Reads Qt's data member 'Qt::ScreenOrientation QScreenData::orientation'.
    """
    #  reads the data member Qt::ScreenOrientation QScreenData::orientation
    return Qt.ScreenOrientation(self._callAs(
        'QScreenData', 'ritual_get_11QScreenData11orientation',
    ))

  @primaryOrientation.GET
  def _getPrimaryOrientation(self) -> Qt.ScreenOrientation:
    """
    Reads Qt's data member 'Qt::ScreenOrientation
    QScreenData::primaryOrientation'.
    """
    #  reads the data member Qt::ScreenOrientation
    #      QScreenData::primaryOrientation
    return Qt.ScreenOrientation(self._callAs(
        'QScreenData', 'ritual_get_11QScreenData18primaryOrientation',
    ))

  @geometry.GET
  def _getGeometry(self) -> QRect:
    """
    Reads Qt's data member 'QRect QScreenData::geometry' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QScreenData. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QScreenData::geometry
    address = self._callAs(
        'QScreenData', 'ritual_get_11QScreenData8geometry',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @availableGeometry.GET
  def _getAvailableGeometry(self) -> QRect:
    """
    Reads Qt's data member 'QRect QScreenData::availableGeometry' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QScreenData. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QScreenData::availableGeometry
    address = self._callAs(
        'QScreenData', 'ritual_get_11QScreenData17availableGeometry',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @refreshRate.GET
  def _getRefreshRate(self) -> float:
    """
    Reads Qt's data member 'qreal QScreenData::refreshRate'.
    """
    #  reads the data member qreal QScreenData::refreshRate
    return self._callAs(
        'QScreenData', 'ritual_get_11QScreenData11refreshRate',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @platformScreen.SET
  def _setPlatformScreen(self, value: QPlatformScreen) -> None:
    """
    Writes Qt's data member 'QPlatformScreen * QScreenData::platformScreen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPlatformScreen
    if not isinstance(value, (QPlatformScreen, NoneType)):
      raise TypeException('platformScreen', value, QPlatformScreen, NoneType)
    #  writes the data member QPlatformScreen * QScreenData::platformScreen
    self._callAs(
        'QScreenData', 'ritual_set_11QScreenData14platformScreen',
        self._addressOf(value),
    )

  @orientation.SET
  def _setOrientation(self, value: Qt.ScreenOrientation) -> None:
    """
    Writes Qt's data member 'Qt::ScreenOrientation QScreenData::orientation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ScreenOrientation):
      raise TypeException('orientation', value, Qt.ScreenOrientation)
    #  writes the data member Qt::ScreenOrientation QScreenData::orientation
    self._callAs(
        'QScreenData', 'ritual_set_11QScreenData11orientation', value.value,
    )

  @primaryOrientation.SET
  def _setPrimaryOrientation(self, value: Qt.ScreenOrientation) -> None:
    """
    Writes Qt's data member 'Qt::ScreenOrientation
    QScreenData::primaryOrientation'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ScreenOrientation):
      raise TypeException('primaryOrientation', value, Qt.ScreenOrientation)
    #  writes the data member Qt::ScreenOrientation
    #      QScreenData::primaryOrientation
    self._callAs(
        'QScreenData', 'ritual_set_11QScreenData18primaryOrientation',
        value.value,
    )

  @geometry.SET
  def _setGeometry(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QScreenData::geometry'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('geometry', value, QRect)
    #  writes the data member QRect QScreenData::geometry
    self._callAs(
        'QScreenData', 'ritual_set_11QScreenData8geometry',
        self._valueOf(value),
    )

  @availableGeometry.SET
  def _setAvailableGeometry(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QScreenData::availableGeometry'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('availableGeometry', value, QRect)
    #  writes the data member QRect QScreenData::availableGeometry
    self._callAs(
        'QScreenData', 'ritual_set_11QScreenData17availableGeometry',
        self._valueOf(value),
    )

  @refreshRate.SET
  def _setRefreshRate(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QScreenData::refreshRate'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('refreshRate', value, int, float)
    #  writes the data member qreal QScreenData::refreshRate
    self._callAs(
        'QScreenData', 'ritual_set_11QScreenData11refreshRate', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QScreenData:
    """
    Gives a new QScreenData made by Qt's copy constructor: a C++ QScreenData
    of its own, which Python owns, holding what this one holds.
    """
    return QScreenData(self)

  def __deepcopy__(self, memo: dict) -> QScreenData:
    """As '__copy__': C++ copies a QScreenData whole."""
    return QScreenData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QScreenData::QScreenData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qscreendata.html#QScreenData
    """
    #  QScreenData::QScreenData()
    self._noteCreation(QScreenData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QScreenDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QScreenData) -> None:
    """
    Notes what was given, for Qt's 'QScreenData::QScreenData(const
    QScreenData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qscreendata.html#QScreenData

    Parameters
    ----------

    other : QScreenData
      Passed on as a value: Qt reads the C++ QScreenData, which stays
      Python's own.
    """
    #  QScreenData::QScreenData(const QScreenData &other)
    self._noteCreation(QScreenData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QScreenDataC1ERKS_',
        self._valueOf(other, 'QScreenData'),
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
