"""
QSslCertificateExtensionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qsslcertificateextension_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSslCertificateExtensionPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData


class QSslCertificateExtensionPrivate(QSharedData):
  """
  The cute side of Qt's QSslCertificateExtensionPrivate: a plain Python
  object standing in front of one C++ QSslCertificateExtensionPrivate.

  It is built on the cute 'QSharedData', as Qt's
  QSslCertificateExtensionPrivate is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a QSslCertificateExtensionPrivate around as a copy, so every C++
  QSslCertificateExtensionPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSslCertificateExtensionPrivate yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSslCertificateExtensionPrivate that Python can read are attributes, 5 in
  all: 'oid', 'name', 'value', 'critical', 'supported'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QSslCertificateExtensionPrivate::~QSslCertificateExtensionPrivate()':
    the destructor: Python removes its C++ QSslCertificateExtensionPrivate by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSslCertificateExtensionPrivate is created at the first use, not
    by 'QSslCertificateExtensionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSslCertificateExtensionPrivate back gives a copy the
    ritual made for Python, in a new cute QSslCertificateExtensionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSslCertificateExtensionPrivate'

  #  Qt's '~QSslCertificateExtensionPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QSslCertificateExtensionPrivate behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN31QSslCertificateExtensionPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSslCertificateExtensionPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  oid = Field()
  name = Field()
  value = Field()
  critical = Field()
  supported = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @oid.GET
  def _getOid(self) -> str:
    """
    Reads Qt's data member 'QString QSslCertificateExtensionPrivate::oid'.
    """
    #  reads the data member QString QSslCertificateExtensionPrivate::oid
    return self.uglySide.call(
        'ritual_get_31QSslCertificateExtensionPrivate3oid',
    )

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QSslCertificateExtensionPrivate::name'.
    """
    #  reads the data member QString QSslCertificateExtensionPrivate::name
    return self.uglySide.call(
        'ritual_get_31QSslCertificateExtensionPrivate4name',
    )

  @value.GET
  def _getValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QSslCertificateExtensionPrivate::value'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSslCertificateExtensionPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVariant QSslCertificateExtensionPrivate::value
    address = self.uglySide.call(
        'ritual_get_31QSslCertificateExtensionPrivate5value',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @critical.GET
  def _getCritical(self) -> bool:
    """
    Reads Qt's data member 'bool QSslCertificateExtensionPrivate::critical'.
    """
    #  reads the data member bool QSslCertificateExtensionPrivate::critical
    return self.uglySide.call(
        'ritual_get_31QSslCertificateExtensionPrivate8critical',
    )

  @supported.GET
  def _getSupported(self) -> bool:
    """
    Reads Qt's data member 'bool QSslCertificateExtensionPrivate::supported'.
    """
    #  reads the data member bool QSslCertificateExtensionPrivate::supported
    return self.uglySide.call(
        'ritual_get_31QSslCertificateExtensionPrivate9supported',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @oid.SET
  def _setOid(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSslCertificateExtensionPrivate::oid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('oid', value, str)
    #  writes the data member QString QSslCertificateExtensionPrivate::oid
    self.uglySide.call(
        'ritual_set_31QSslCertificateExtensionPrivate3oid', value,
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSslCertificateExtensionPrivate::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QSslCertificateExtensionPrivate::name
    self.uglySide.call(
        'ritual_set_31QSslCertificateExtensionPrivate4name', value,
    )

  @value.SET
  def _setValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QSslCertificateExtensionPrivate::value'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('value', value, QVariant)
    #  writes the data member QVariant QSslCertificateExtensionPrivate::value
    self.uglySide.call(
        'ritual_set_31QSslCertificateExtensionPrivate5value',
        self._valueOf(value),
    )

  @critical.SET
  def _setCritical(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSslCertificateExtensionPrivate::critical'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('critical', value, bool)
    #  writes the data member bool QSslCertificateExtensionPrivate::critical
    self.uglySide.call(
        'ritual_set_31QSslCertificateExtensionPrivate8critical', value,
    )

  @supported.SET
  def _setSupported(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSslCertificateExtensionPrivate::supported'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('supported', value, bool)
    #  writes the data member bool QSslCertificateExtensionPrivate::supported
    self.uglySide.call(
        'ritual_set_31QSslCertificateExtensionPrivate9supported', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSslCertificateExtensionPrivate:
    """
    Gives a new QSslCertificateExtensionPrivate made by Qt's copy
    constructor: a C++ QSslCertificateExtensionPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QSslCertificateExtensionPrivate(self)

  def __deepcopy__(self, memo: dict) -> QSslCertificateExtensionPrivate:
    """As '__copy__': C++ copies a QSslCertificateExtensionPrivate whole."""
    return QSslCertificateExtensionPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSslCertificateExtensionPrivate::QSslCertificateExtensionPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslcertificateextensionprivate.html
    """
    #  QSslCertificateExtensionPrivate::QSslCertificateExtensionPrivate()
    self._noteCreation(
        QSslCertificateExtensionPrivate, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN31QSslCertificateExtensionPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSslCertificateExtensionPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSslCertificateExtensionPrivate::QSslCertificateExtensionPrivate(const
    QSslCertificateExtensionPrivate &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslcertificateextensionprivate.html

    Parameters
    ----------

    other : QSslCertificateExtensionPrivate
      Passed on as a value: Qt reads the C++ QSslCertificateExtensionPrivate,
      which stays Python's own.
    """
    #  QSslCertificateExtensionPrivate::QSslCertificateExtensionPrivate(const
    #      QSslCertificateExtensionPrivate &other)
    self._noteCreation(
        QSslCertificateExtensionPrivate, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN31QSslCertificateExtensionPrivateC1ERKS_',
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
