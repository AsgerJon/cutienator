"""
QWebEngineGlobalSettingsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebengineglobalsettings_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebEngineGlobalSettingsPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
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
from . import QWebEngineGlobalSettings

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QWebEngineGlobalSettingsPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebEngineGlobalSettingsPrivate: a plain Python
  object standing in front of one C++ QWebEngineGlobalSettingsPrivate.

  C++ hands a QWebEngineGlobalSettingsPrivate around as a copy, so every C++
  QWebEngineGlobalSettingsPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QWebEngineGlobalSettingsPrivate that has a ritual
  and that Python can call so far, 2 names in all: 'instance',
  'configureStubHostResolver'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QWebEngineGlobalSettingsPrivate that
  Python can read are attributes, 3 in all: 'dnsMode',
  'insecureDnsClientEnabled', 'additionalInsecureDnsTypesEnabled'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QWebEngineGlobalSettingsPrivate::~QWebEngineGlobalSettingsPrivate()':
    the destructor: Python removes its C++ QWebEngineGlobalSettingsPrivate by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QWebEngineGlobalSettingsPrivate is created at the first use, not
    by 'QWebEngineGlobalSettingsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineGlobalSettingsPrivate back gives a copy the
    ritual made for Python, in a new cute QWebEngineGlobalSettingsPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def instance() -> Optional[QWebEngineGlobalSettingsPrivate]:
    """
    Calls Qt's 'QWebEngineGlobalSettingsPrivate
    *QWebEngineGlobalSettingsPrivate::instance()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineglobalsettingsprivate.html#instance

    Returns
    -------

    Optional[QWebEngineGlobalSettingsPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineGlobalSettingsPrivate
    #      *QWebEngineGlobalSettingsPrivate::instance()
    address = Rituals.callFrom(
        'QtWebEngineCore',
        'ritual_ZN31QWebEngineGlobalSettingsPrivate8instanceEv',
    )
    return QWebEngineGlobalSettingsPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineGlobalSettingsPrivate'

  #  Qt's '~QWebEngineGlobalSettingsPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QWebEngineGlobalSettingsPrivate behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN31QWebEngineGlobalSettingsPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebEngineGlobalSettingsPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  dnsMode = Field()
  insecureDnsClientEnabled = Field()
  additionalInsecureDnsTypesEnabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dnsMode.GET
  def _getDnsMode(self) -> QWebEngineGlobalSettings.SecureDnsMode:
    """
    Reads Qt's data member 'QWebEngineGlobalSettings::SecureDnsMode
    QWebEngineGlobalSettingsPrivate::dnsMode'.
    """
    #  reads the data member QWebEngineGlobalSettings::SecureDnsMode
    #      QWebEngineGlobalSettingsPrivate::dnsMode
    return QWebEngineGlobalSettings.SecureDnsMode(self.uglySide.call(
        'ritual_get_31QWebEngineGlobalSettingsPrivate7dnsMode',
    ))

  @insecureDnsClientEnabled.GET
  def _getInsecureDnsClientEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineGlobalSettingsPrivate::insecureDnsClientEnabled'.
    """
    #  reads the data member const bool
    #      QWebEngineGlobalSettingsPrivate::insecureDnsClientEnabled
    return self.uglySide.call(
        'ritual_get_31QWebEngineGlobalSettingsPrivate24insecureDnsClientEna'
        'bled',
    )

  @additionalInsecureDnsTypesEnabled.GET
  def _getAdditionalInsecureDnsTypesEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineGlobalSettingsPrivate::additionalInsecureDnsTypesEnabled'.
    """
    #  reads the data member const bool
    #      QWebEngineGlobalSettingsPrivate::additionalInsecureDnsTypesEnabled
    return self.uglySide.call(
        'ritual_get_31QWebEngineGlobalSettingsPrivate33additionalInsecureDn'
        'sTypesEnabled',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dnsMode.SET
  def _setDnsMode(
      self,
      value: QWebEngineGlobalSettings.SecureDnsMode,
  ) -> None:
    """
    Writes Qt's data member 'QWebEngineGlobalSettings::SecureDnsMode
    QWebEngineGlobalSettingsPrivate::dnsMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QWebEngineGlobalSettings.SecureDnsMode):
      raise TypeException(
          'dnsMode', value, QWebEngineGlobalSettings.SecureDnsMode)
    #  writes the data member QWebEngineGlobalSettings::SecureDnsMode
    #      QWebEngineGlobalSettingsPrivate::dnsMode
    self.uglySide.call(
        'ritual_set_31QWebEngineGlobalSettingsPrivate7dnsMode', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebEngineGlobalSettingsPrivate:
    """
    Gives a new QWebEngineGlobalSettingsPrivate made by Qt's copy
    constructor: a C++ QWebEngineGlobalSettingsPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QWebEngineGlobalSettingsPrivate(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineGlobalSettingsPrivate:
    """As '__copy__': C++ copies a QWebEngineGlobalSettingsPrivate whole."""
    return QWebEngineGlobalSettingsPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineGlobalSettingsPrivate::QWebEngineGlobalSettingsPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineglobalsettingsprivate.html
    """
    #  QWebEngineGlobalSettingsPrivate::QWebEngineGlobalSettingsPrivate()
    self._noteCreation(
        QWebEngineGlobalSettingsPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN31QWebEngineGlobalSettingsPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QWebEngineGlobalSettingsPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineGlobalSettingsPrivate::QWebEngineGlobalSettingsPrivate(const
    QWebEngineGlobalSettingsPrivate &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineglobalsettingsprivate.html

    Parameters
    ----------

    other : QWebEngineGlobalSettingsPrivate
      Passed on as a value: Qt reads the C++ QWebEngineGlobalSettingsPrivate,
      which stays Python's own.
    """
    #  QWebEngineGlobalSettingsPrivate::QWebEngineGlobalSettingsPrivate(const
    #      QWebEngineGlobalSettingsPrivate &other)
    self._noteCreation(
        QWebEngineGlobalSettingsPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN31QWebEngineGlobalSettingsPrivateC1ERKS_',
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

  def configureStubHostResolver(self) -> None:
    """
    Calls Qt's 'void
    QWebEngineGlobalSettingsPrivate::configureStubHostResolver()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineglobalsettingsprivate.html
    """
    #  void QWebEngineGlobalSettingsPrivate::configureStubHostResolver()
    self.uglySide.call(
        'ritual_ZN31QWebEngineGlobalSettingsPrivate25configureStubHostResol'
        'verEv',
    )
