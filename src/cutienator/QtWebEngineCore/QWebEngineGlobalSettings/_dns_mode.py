"""
QWebEngineGlobalSettings::DnsMode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/qwebengineglobalsettings.h, Qt 6.12.0. Changes made here
#  are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ...cute import CuteMixin, MetaCute
from ...occult import Rituals
from ...QtCore import QStringList
from .. import QWebEngineGlobalSettings


class DnsMode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebEngineGlobalSettings::DnsMode: a plain Python
  object standing in front of one C++ QWebEngineGlobalSettings::DnsMode.

  C++ hands a QWebEngineGlobalSettings::DnsMode around as a copy, so every
  C++ QWebEngineGlobalSettings::DnsMode behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QWebEngineGlobalSettings::DnsMode yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QWebEngineGlobalSettings::DnsMode that Python can read are attributes, 2 in
  all: 'secureMode', 'serverTemplates'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebEngineGlobalSettings::DnsMode::~DnsMode()': the destructor:
    Python removes its C++ QWebEngineGlobalSettings::DnsMode by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QWebEngineGlobalSettings::DnsMode is created by
    'QWebEngineGlobalSettings::DnsMode(...)' at once where it is handed a
    cute object, a list, a map or memory, which Qt reads as it is then, as
    C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineGlobalSettings::DnsMode back gives a copy
    the ritual made for Python, in a new cute
    QWebEngineGlobalSettings::DnsMode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineGlobalSettings::DnsMode'

  #  Qt's '~QWebEngineGlobalSettings::DnsMode()'. Naming it makes this a
  #  value class: Python owns every C++ QWebEngineGlobalSettings::DnsMode
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QWebEngineGlobalSettings7DnsModeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebEngineGlobalSettings::DnsMode, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  secureMode = Field()
  serverTemplates = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @secureMode.GET
  def _getSecureMode(self) -> QWebEngineGlobalSettings.SecureDnsMode:
    """
    Reads Qt's data member 'QWebEngineGlobalSettings::SecureDnsMode
    QWebEngineGlobalSettings::DnsMode::secureMode'.
    """
    #  reads the data member SecureDnsMode
    #      QWebEngineGlobalSettings::DnsMode::secureMode
    return QWebEngineGlobalSettings.SecureDnsMode(self.uglySide.call(
        'ritual_get_24QWebEngineGlobalSettings7DnsMode10secureMode',
    ))

  @serverTemplates.GET
  def _getServerTemplates(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QWebEngineGlobalSettings::DnsMode::serverTemplates' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QWebEngineGlobalSettings::DnsMode. It keeps this object alive while
    it is held.
    """
    #  reads the data member QStringList
    #      QWebEngineGlobalSettings::DnsMode::serverTemplates
    address = self.uglySide.call(
        'ritual_get_24QWebEngineGlobalSettings7DnsMode15serverTemplates',
    )
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @secureMode.SET
  def _setSecureMode(
      self,
      value: QWebEngineGlobalSettings.SecureDnsMode,
  ) -> None:
    """
    Writes Qt's data member 'QWebEngineGlobalSettings::SecureDnsMode
    QWebEngineGlobalSettings::DnsMode::secureMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QWebEngineGlobalSettings.SecureDnsMode):
      raise TypeException(
          'secureMode', value, QWebEngineGlobalSettings.SecureDnsMode)
    #  writes the data member SecureDnsMode
    #      QWebEngineGlobalSettings::DnsMode::secureMode
    self.uglySide.call(
        'ritual_set_24QWebEngineGlobalSettings7DnsMode10secureMode',
        value.value,
    )

  @serverTemplates.SET
  def _setServerTemplates(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QWebEngineGlobalSettings::DnsMode::serverTemplates'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('serverTemplates', value, QStringList)
    #  writes the data member QStringList
    #      QWebEngineGlobalSettings::DnsMode::serverTemplates
    self.uglySide.call(
        'ritual_set_24QWebEngineGlobalSettings7DnsMode15serverTemplates',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DnsMode:
    """
    Gives a new QWebEngineGlobalSettings::DnsMode made by Qt's copy
    constructor: a C++ QWebEngineGlobalSettings::DnsMode of its own, which
    Python owns, holding what this one holds.
    """
    return DnsMode(self)

  def __deepcopy__(self, memo: dict) -> DnsMode:
    """As '__copy__': C++ copies a QWebEngineGlobalSettings::DnsMode whole."""
    return DnsMode(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineGlobalSettings::DnsMode::DnsMode()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineglobalsettings-dnsmode.html#DnsMode
    """
    #  QWebEngineGlobalSettings::DnsMode::DnsMode()
    self._noteCreation(DnsMode, lambda: Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN24QWebEngineGlobalSettings7DnsModeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: DnsMode) -> None:
    """
    Calls Qt's 'QWebEngineGlobalSettings::DnsMode::DnsMode(const
    QWebEngineGlobalSettings::DnsMode &other)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineglobalsettings-dnsmode.html#DnsMode

    Parameters
    ----------

    other : DnsMode
      Passed on as a value: Qt reads the C++
      QWebEngineGlobalSettings::DnsMode, which stays Python's own.
    """
    #  QWebEngineGlobalSettings::DnsMode::DnsMode(const
    #      QWebEngineGlobalSettings::DnsMode &other)
    self._noteCreation(DnsMode, lambda: Rituals.callFrom(
        'QtWebEngineCore',
        'ritual_ZN24QWebEngineGlobalSettings7DnsModeC1ERKS0_',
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
