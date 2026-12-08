"""
QNativeIpcKeyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qtipccommon_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QNativeIpcKeyPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QNativeIpcKey
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QNativeIpcKey = WAIT['QNativeIpcKey']


class QNativeIpcKeyPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNativeIpcKeyPrivate: a plain Python object standing
  in front of one C++ QNativeIpcKeyPrivate.

  C++ hands a QNativeIpcKeyPrivate around as a copy, so every C++
  QNativeIpcKeyPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QNativeIpcKeyPrivate that has a ritual and that
  Python can call so far, 4 names in all: 'legacyKey', 'setLegacyKey',
  'setNativeAndLegacyKeys', 'makeExtended'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QNativeIpcKeyPrivate that
  Python can read are attributes, 1 in all: 'legacyKey_'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNativeIpcKeyPrivate::~QNativeIpcKeyPrivate()': the destructor:
    Python removes its C++ QNativeIpcKeyPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QNativeIpcKeyPrivate is created at the first use, not by
    'QNativeIpcKeyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNativeIpcKeyPrivate back gives a copy the ritual
    made for Python, in a new cute QNativeIpcKeyPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QNativeIpcKey)
  def legacyKey(key: QNativeIpcKey) -> str:
    """
    Calls Qt's 'QString QNativeIpcKeyPrivate::legacyKey(const QNativeIpcKey
    &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeipckeyprivate.html#legacyKey

    Parameters
    ----------

    key : QNativeIpcKey
      Passed on as a value: Qt reads the C++ QNativeIpcKey, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QNativeIpcKeyPrivate::legacyKey(const QNativeIpcKey &key)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN20QNativeIpcKeyPrivate9legacyKeyERK13QNativeIpcKey',
        CuteMixin._valueOf(key),
    )

  @staticmethod
  @overload(QNativeIpcKey, str)
  def setLegacyKey(key: QNativeIpcKey, legacyKey: str) -> None:
    """
    Calls Qt's 'void QNativeIpcKeyPrivate::setLegacyKey(QNativeIpcKey &key,
    const QString &legacyKey)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeipckeyprivate.html#setLegacyKey

    Parameters
    ----------

    key : QNativeIpcKey
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    legacyKey : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QNativeIpcKeyPrivate::setLegacyKey(QNativeIpcKey &key, const
    #      QString &legacyKey)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN20QNativeIpcKeyPrivate12setLegacyKeyER13QNativeIpcKeyRK7Q'
        'String',
        CuteMixin._addressOf(key), legacyKey,
    )

  @staticmethod
  @overload(QNativeIpcKey, str, str)
  def setNativeAndLegacyKeys(
      key: QNativeIpcKey,
      nativeKey: str,
      legacyKey: str,
  ) -> None:
    """
    Calls Qt's 'void
    QNativeIpcKeyPrivate::setNativeAndLegacyKeys(QNativeIpcKey &key, const
    QString &nativeKey, const QString &legacyKey)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeipckeyprivate.html#setNativeAndLegacyKeys

    Parameters
    ----------

    key : QNativeIpcKey
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    nativeKey : str
      Passed on as it is: a QString is made of it for the call.

    legacyKey : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QNativeIpcKeyPrivate::setNativeAndLegacyKeys(QNativeIpcKey &key,
    #      const QString &nativeKey, const QString &legacyKey)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN20QNativeIpcKeyPrivate22setNativeAndLegacyKeysER13QNative'
        'IpcKeyRK7QStringS4_',
        CuteMixin._addressOf(key), nativeKey, legacyKey,
    )

  @staticmethod
  @overload(QNativeIpcKey)
  def makeExtended(key: QNativeIpcKey) -> Optional[QNativeIpcKeyPrivate]:
    """
    Calls Qt's 'QNativeIpcKeyPrivate
    *QNativeIpcKeyPrivate::makeExtended(QNativeIpcKey &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeipckeyprivate.html#makeExtended

    Parameters
    ----------

    key : QNativeIpcKey
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QNativeIpcKeyPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNativeIpcKeyPrivate *QNativeIpcKeyPrivate::makeExtended(QNativeIpcKey
    #      &key)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN20QNativeIpcKeyPrivate12makeExtendedER13QNativeIpcKey',
        CuteMixin._addressOf(key),
    )
    return QNativeIpcKeyPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNativeIpcKeyPrivate'

  #  Qt's '~QNativeIpcKeyPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QNativeIpcKeyPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QNativeIpcKeyPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNativeIpcKeyPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  legacyKey_ = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @legacyKey_.GET
  def _getLegacyKey_(self) -> str:
    """
    Reads Qt's data member 'QString QNativeIpcKeyPrivate::legacyKey_'.
    """
    #  reads the data member QString QNativeIpcKeyPrivate::legacyKey_
    return self.uglySide.call(
        'ritual_get_20QNativeIpcKeyPrivate10legacyKey_',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @legacyKey_.SET
  def _setLegacyKey_(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QNativeIpcKeyPrivate::legacyKey_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('legacyKey_', value, str)
    #  writes the data member QString QNativeIpcKeyPrivate::legacyKey_
    self.uglySide.call(
        'ritual_set_20QNativeIpcKeyPrivate10legacyKey_', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNativeIpcKeyPrivate:
    """
    Gives a new QNativeIpcKeyPrivate made by Qt's copy constructor: a C++
    QNativeIpcKeyPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QNativeIpcKeyPrivate(self)

  def __deepcopy__(self, memo: dict) -> QNativeIpcKeyPrivate:
    """As '__copy__': C++ copies a QNativeIpcKeyPrivate whole."""
    return QNativeIpcKeyPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QNativeIpcKeyPrivate::QNativeIpcKeyPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeipckeyprivate.html#QNativeIpcKeyPrivate
    """
    #  QNativeIpcKeyPrivate::QNativeIpcKeyPrivate()
    self._noteCreation(QNativeIpcKeyPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QNativeIpcKeyPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QNativeIpcKeyPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QNativeIpcKeyPrivate::QNativeIpcKeyPrivate(const QNativeIpcKeyPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeipckeyprivate.html#QNativeIpcKeyPrivate

    Parameters
    ----------

    other : QNativeIpcKeyPrivate
      Passed on as a value: Qt reads the C++ QNativeIpcKeyPrivate, which
      stays Python's own.
    """
    #  QNativeIpcKeyPrivate::QNativeIpcKeyPrivate(const QNativeIpcKeyPrivate
    #      &other)
    self._noteCreation(QNativeIpcKeyPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QNativeIpcKeyPrivateC1ERKS_',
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
