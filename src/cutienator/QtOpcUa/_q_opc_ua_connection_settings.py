"""
QOpcUaConnectionSettings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/qopcuaconnectionsettings.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QStringList


class QOpcUaConnectionSettings(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpcUaConnectionSettings: a plain Python object
  standing in front of one C++ QOpcUaConnectionSettings.

  C++ hands a QOpcUaConnectionSettings around as a copy, so every C++
  QOpcUaConnectionSettings behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpcUaConnectionSettings that has a ritual and that
  Python can call so far, 13 names in all: 'swap', 'sessionLocaleIds',
  'setSessionLocaleIds', 'secureChannelLifeTime', 'setSecureChannelLifeTime',
  'sessionTimeout', 'setSessionTimeout', 'requestTimeout',
  'setRequestTimeout', 'connectTimeout', 'setConnectTimeout', '__eq__',
  '__ne__'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpcUaConnectionSettings &QOpcUaConnectionSettings::operator=(const
    QOpcUaConnectionSettings &rhs)': assignment: Python binds a name and has
    no operator for it.
  - Qt's 'QOpcUaConnectionSettings::QOpcUaConnectionSettings(
    QOpcUaConnectionSettings &&other)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QOpcUaConnectionSettings
    &QOpcUaConnectionSettings::operator=(QOpcUaConnectionSettings &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QOpcUaConnectionSettings::~QOpcUaConnectionSettings()': the
    destructor: Python removes its C++ QOpcUaConnectionSettings by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QOpcUaConnectionSettings is created by
    'QOpcUaConnectionSettings(...)' at once where it is handed a cute object,
    a list, a map or memory, which Qt reads as it is then, as C++ does; else
    at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpcUaConnectionSettings back gives a copy the ritual
    made for Python, in a new cute QOpcUaConnectionSettings.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaConnectionSettings'

  #  Qt's '~QOpcUaConnectionSettings()'. Naming it makes this a value class:
  #  Python owns every C++ QOpcUaConnectionSettings behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QOpcUaConnectionSettingsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def sessionLocaleIds(self) -> QStringList:
    """
    Calls Qt's 'QStringList QOpcUaConnectionSettings::sessionLocaleIds()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaconnectionsettings.html#sessionLocaleIds

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QOpcUaConnectionSettings::sessionLocaleIds() const
    address = self.uglySide.call(
        'ritual_ZNK24QOpcUaConnectionSettings16sessionLocaleIdsEv',
    )
    return QStringList._cuteOwning(address)

  def secureChannelLifeTime(self) -> int:
    """
    Calls Qt's 'std::chrono::milliseconds
    QOpcUaConnectionSettings::secureChannelLifeTime() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaconnectionsettings.html

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::milliseconds' says.
    """
    #  std::chrono::milliseconds
    #      QOpcUaConnectionSettings::secureChannelLifeTime() const
    return self.uglySide.call(
        'ritual_ZNK24QOpcUaConnectionSettings21secureChannelLifeTimeEv',
    )

  def sessionTimeout(self) -> int:
    """
    Calls Qt's 'std::chrono::milliseconds
    QOpcUaConnectionSettings::sessionTimeout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaconnectionsettings.html#sessionTimeout

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::milliseconds' says.
    """
    #  std::chrono::milliseconds QOpcUaConnectionSettings::sessionTimeout()
    #      const
    return self.uglySide.call(
        'ritual_ZNK24QOpcUaConnectionSettings14sessionTimeoutEv',
    )

  def requestTimeout(self) -> int:
    """
    Calls Qt's 'std::chrono::milliseconds
    QOpcUaConnectionSettings::requestTimeout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaconnectionsettings.html#requestTimeout

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::milliseconds' says.
    """
    #  std::chrono::milliseconds QOpcUaConnectionSettings::requestTimeout()
    #      const
    return self.uglySide.call(
        'ritual_ZNK24QOpcUaConnectionSettings14requestTimeoutEv',
    )

  def connectTimeout(self) -> int:
    """
    Calls Qt's 'std::chrono::milliseconds
    QOpcUaConnectionSettings::connectTimeout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaconnectionsettings.html#connectTimeout

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::milliseconds' says.
    """
    #  std::chrono::milliseconds QOpcUaConnectionSettings::connectTimeout()
    #      const
    return self.uglySide.call(
        'ritual_ZNK24QOpcUaConnectionSettings14connectTimeoutEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QStringList)
  def setSessionLocaleIds(self, localeIds: QStringList) -> None:
    """
    Calls Qt's 'void QOpcUaConnectionSettings::setSessionLocaleIds(const
    QStringList &localeIds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaconnectionsettings.html#setSessionLocaleIds

    Parameters
    ----------

    localeIds : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QOpcUaConnectionSettings::setSessionLocaleIds(const QStringList
    #      &localeIds)
    self.uglySide.call(
        'ritual_ZN24QOpcUaConnectionSettings19setSessionLocaleIdsERK5QListI'
        '7QStringE',
        self._valueOf(localeIds),
    )

  @overload(int)
  def setSecureChannelLifeTime(self, lifeTime: int) -> None:
    """
    Calls Qt's 'void
    QOpcUaConnectionSettings::setSecureChannelLifeTime(std::chrono::
    milliseconds lifeTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaconnectionsettings.html

    Parameters
    ----------

    lifeTime : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.
    """
    #  void QOpcUaConnectionSettings::setSecureChannelLifeTime(std::chrono::
    #      milliseconds lifeTime)
    self.uglySide.call(
        'ritual_ZN24QOpcUaConnectionSettings24setSecureChannelLifeTimeENSt6'
        'chrono8durationIlSt5ratioILl1ELl1000EEEE',
        lifeTime,
    )

  @overload(int)
  def setSessionTimeout(self, timeout: int) -> None:
    """
    Calls Qt's 'void
    QOpcUaConnectionSettings::setSessionTimeout(std::chrono::milliseconds
    timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaconnectionsettings.html#setSessionTimeout

    Parameters
    ----------

    timeout : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.
    """
    #  void QOpcUaConnectionSettings::setSessionTimeout(std::chrono::
    #      milliseconds timeout)
    self.uglySide.call(
        'ritual_ZN24QOpcUaConnectionSettings17setSessionTimeoutENSt6chrono8'
        'durationIlSt5ratioILl1ELl1000EEEE',
        timeout,
    )

  @overload(int)
  def setRequestTimeout(self, timeout: int) -> None:
    """
    Calls Qt's 'void
    QOpcUaConnectionSettings::setRequestTimeout(std::chrono::milliseconds
    timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaconnectionsettings.html#setRequestTimeout

    Parameters
    ----------

    timeout : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.
    """
    #  void QOpcUaConnectionSettings::setRequestTimeout(std::chrono::
    #      milliseconds timeout)
    self.uglySide.call(
        'ritual_ZN24QOpcUaConnectionSettings17setRequestTimeoutENSt6chrono8'
        'durationIlSt5ratioILl1ELl1000EEEE',
        timeout,
    )

  @overload(int)
  def setConnectTimeout(self, timeout: int) -> None:
    """
    Calls Qt's 'void
    QOpcUaConnectionSettings::setConnectTimeout(std::chrono::milliseconds
    timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaconnectionsettings.html#setConnectTimeout

    Parameters
    ----------

    timeout : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.
    """
    #  void QOpcUaConnectionSettings::setConnectTimeout(std::chrono::
    #      milliseconds timeout)
    self.uglySide.call(
        'ritual_ZN24QOpcUaConnectionSettings17setConnectTimeoutENSt6chrono8'
        'durationIlSt5ratioILl1ELl1000EEEE',
        timeout,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpcUaConnectionSettings:
    """
    Gives a new QOpcUaConnectionSettings made by Qt's copy constructor: a C++
    QOpcUaConnectionSettings of its own, which Python owns, holding what this
    one holds.
    """
    return QOpcUaConnectionSettings(self)

  def __deepcopy__(self, memo: dict) -> QOpcUaConnectionSettings:
    """As '__copy__': C++ copies a QOpcUaConnectionSettings whole."""
    return QOpcUaConnectionSettings(self)

  @overload(THIS)
  def __eq__(self, rhs: QOpcUaConnectionSettings) -> bool:
    """
    Calls Qt's 'bool operator==(const QOpcUaConnectionSettings &lhs, const
    QOpcUaConnectionSettings &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaconnectionsettings.html#operator==

    Parameters
    ----------

    rhs : QOpcUaConnectionSettings
      Passed on as a value: Qt reads the C++ QOpcUaConnectionSettings, which
      stays Python's own.
    """
    #  bool operator==(const QOpcUaConnectionSettings &lhs, const
    #      QOpcUaConnectionSettings &rhs)
    return Rituals.callFrom(
        'QtOpcUa', 'ritual_ZeqRK24QOpcUaConnectionSettingsS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QOpcUaConnectionSettings) -> bool:
    """
    Calls Qt's 'bool operator!=(const QOpcUaConnectionSettings &lhs, const
    QOpcUaConnectionSettings &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaconnectionsettings.html#operator!=

    Parameters
    ----------

    rhs : QOpcUaConnectionSettings
      Passed on as a value: Qt reads the C++ QOpcUaConnectionSettings, which
      stays Python's own.
    """
    #  bool operator!=(const QOpcUaConnectionSettings &lhs, const
    #      QOpcUaConnectionSettings &rhs)
    return Rituals.callFrom(
        'QtOpcUa', 'ritual_ZneRK24QOpcUaConnectionSettingsS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpcUaConnectionSettings::QOpcUaConnectionSettings()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaconnectionsettings.html
    """
    #  QOpcUaConnectionSettings::QOpcUaConnectionSettings()
    self._noteCreation(QOpcUaConnectionSettings, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN24QOpcUaConnectionSettingsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QOpcUaConnectionSettings) -> None:
    """
    Calls Qt's 'QOpcUaConnectionSettings::QOpcUaConnectionSettings(const
    QOpcUaConnectionSettings &other)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaconnectionsettings.html

    Parameters
    ----------

    other : QOpcUaConnectionSettings
      Passed on as a value: Qt reads the C++ QOpcUaConnectionSettings, which
      stays Python's own.
    """
    #  QOpcUaConnectionSettings::QOpcUaConnectionSettings(const
    #      QOpcUaConnectionSettings &other)
    self._noteCreation(QOpcUaConnectionSettings, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN24QOpcUaConnectionSettingsC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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

  @overload(THIS)
  def swap(self, other: QOpcUaConnectionSettings) -> None:
    """
    Calls Qt's 'void QOpcUaConnectionSettings::swap(QOpcUaConnectionSettings
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaconnectionsettings.html#swap

    Parameters
    ----------

    other : QOpcUaConnectionSettings
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QOpcUaConnectionSettings::swap(QOpcUaConnectionSettings &other)
    self.uglySide.call(
        'ritual_ZN24QOpcUaConnectionSettings4swapERS_',
        self._addressOf(other),
    )
