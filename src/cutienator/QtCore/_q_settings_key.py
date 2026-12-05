"""
QSettingsKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qsettings_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSettingsKey to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import Qt, QString


class QSettingsKey(QString):
  """
  The cute side of Qt's QSettingsKey: a plain Python object standing in front
  of one C++ QSettingsKey.

  It is built on the cute 'QString', as Qt's QSettingsKey is built on Qt's
  QString, and has everything that class has.

  C++ hands a QSettingsKey around as a copy, so every C++ QSettingsKey behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSettingsKey that has a ritual and that Python can
  call so far, 2 names in all: 'originalCaseKey', 'originalKeyPosition'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSettingsKey::~QSettingsKey()': the destructor: Python removes its
    C++ QSettingsKey by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSettingsKey is created at the first use, not by
    'QSettingsKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSettingsKey back gives a copy the ritual made for
    Python, in a new cute QSettingsKey.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSettingsKey'

  #  Qt's '~QSettingsKey()'. Naming it makes this a value class: Python owns
  #  every C++ QSettingsKey behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QSettingsKeyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def originalCaseKey(self) -> str:
    """
    Calls Qt's 'QString QSettingsKey::originalCaseKey() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsettingskey.html#originalCaseKey

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSettingsKey::originalCaseKey() const
    return self.uglySide.call('ritual_ZNK12QSettingsKey15originalCaseKeyEv')

  def originalKeyPosition(self) -> int:
    """
    Calls Qt's 'qsizetype QSettingsKey::originalKeyPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsettingskey.html#originalKeyPosition
    """
    #  qsizetype QSettingsKey::originalKeyPosition() const
    return self.uglySide.call(
        'ritual_ZNK12QSettingsKey19originalKeyPositionEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSettingsKey:
    """
    Gives a new QSettingsKey made by Qt's copy constructor: a C++
    QSettingsKey of its own, which Python owns, holding what this one holds.
    """
    return QSettingsKey(self)

  def __deepcopy__(self, memo: dict) -> QSettingsKey:
    """As '__copy__': C++ copies a QSettingsKey whole."""
    return QSettingsKey(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, Qt.CaseSensitivity)
  @overload(str, Qt.CaseSensitivity, int)
  def __init__(self, key: str, cs: Qt.CaseSensitivity, a2: int = -1) -> None:
    """
    Notes what was given, for Qt's 'QSettingsKey::QSettingsKey(const QString
    &key, Qt::CaseSensitivity cs, qsizetype a2)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qsettingskey.html#QSettingsKey

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number.

    a2 : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  QSettingsKey::QSettingsKey(const QString &key, Qt::CaseSensitivity cs,
    #      qsizetype a2)
    self._noteCreation(QSettingsKey, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN12QSettingsKeyC1ERK7QStringN2Qt15CaseSensitivityEx',
        key, cs.value, a2,
    ))

  @overload(THIS)
  def __init__(self, other: QSettingsKey) -> None:
    """
    Notes what was given, for Qt's 'QSettingsKey::QSettingsKey(const
    QSettingsKey &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsettingskey.html#QSettingsKey

    Parameters
    ----------

    other : QSettingsKey
      Passed on as a value: Qt reads the C++ QSettingsKey, which stays
      Python's own.
    """
    #  QSettingsKey::QSettingsKey(const QSettingsKey &other)
    self._noteCreation(QSettingsKey, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QSettingsKeyC1ERKS_', self._valueOf(other),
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
