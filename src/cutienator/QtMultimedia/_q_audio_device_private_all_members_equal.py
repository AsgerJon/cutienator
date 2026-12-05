"""
QAudioDevicePrivateAllMembersEqual binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qaudiodevice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAudioDevicePrivateAllMembersEqual to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QAudioDevicePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioDevicePrivate = WAIT['QAudioDevicePrivate']


class QAudioDevicePrivateAllMembersEqual(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAudioDevicePrivateAllMembersEqual: a plain Python
  object standing in front of one C++ QAudioDevicePrivateAllMembersEqual.

  C++ hands a QAudioDevicePrivateAllMembersEqual around as a copy, so every
  C++ QAudioDevicePrivateAllMembersEqual behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QAudioDevicePrivateAllMembersEqual that has a ritual
  and that Python can call so far, 1 name in all: '__call__'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QAudioDevicePrivateAllMembersEqual::~QAudioDevicePrivateAllMembersEqual(
    )': the destructor: Python removes its C++
    QAudioDevicePrivateAllMembersEqual by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QAudioDevicePrivateAllMembersEqual is created at the first use,
    not by 'QAudioDevicePrivateAllMembersEqual(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAudioDevicePrivateAllMembersEqual back gives a copy
    the ritual made for Python, in a new cute
    QAudioDevicePrivateAllMembersEqual.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAudioDevicePrivateAllMembersEqual'

  #  Qt's '~QAudioDevicePrivateAllMembersEqual()'. Naming it makes this a
  #  value class: Python owns every C++ QAudioDevicePrivateAllMembersEqual
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN34QAudioDevicePrivateAllMembersEqualD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAudioDevicePrivateAllMembersEqual:
    """
    Gives a new QAudioDevicePrivateAllMembersEqual made by Qt's copy
    constructor: a C++ QAudioDevicePrivateAllMembersEqual of its own, which
    Python owns, holding what this one holds.
    """
    return QAudioDevicePrivateAllMembersEqual(self)

  def __deepcopy__(self, memo: dict) -> QAudioDevicePrivateAllMembersEqual:
    """As '__copy__': C++ copies a QAudioDevicePrivateAllMembersEqual whole."""
    return QAudioDevicePrivateAllMembersEqual(self)

  @overload(QAudioDevicePrivate, QAudioDevicePrivate)
  def __call__(
      self,
      lhs: QAudioDevicePrivate,
      rhs: QAudioDevicePrivate,
  ) -> bool:
    """
    Calls Qt's 'bool QAudioDevicePrivateAllMembersEqual::operator()(const
    QAudioDevicePrivate &lhs, const QAudioDevicePrivate &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiodeviceprivateallmembersequal.html#operator()

    Parameters
    ----------

    lhs : QAudioDevicePrivate
      Passed on as a value: Qt reads the C++ QAudioDevicePrivate, which stays
      Python's own.

    rhs : QAudioDevicePrivate
      Passed on as a value: Qt reads the C++ QAudioDevicePrivate, which stays
      Python's own.
    """
    #  bool QAudioDevicePrivateAllMembersEqual::operator()(const
    #      QAudioDevicePrivate &lhs, const QAudioDevicePrivate &rhs)
    return self.uglySide.call(
        'ritual_ZN34QAudioDevicePrivateAllMembersEqualclERK19QAudioDevicePr'
        'ivateS2_',
        self._valueOf(lhs), self._valueOf(rhs),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAudioDevicePrivateAllMembersEqual::QAudioDevicePrivateAllMembersEqual(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiodeviceprivateallmembersequal.html
    """
    #  QAudioDevicePrivateAllMembersEqual::
    #      QAudioDevicePrivateAllMembersEqual()
    self._noteCreation(
        QAudioDevicePrivateAllMembersEqual, lambda: Rituals.callFrom(
            'QtMultimedia',
            'ritual_ZN34QAudioDevicePrivateAllMembersEqualC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QAudioDevicePrivateAllMembersEqual) -> None:
    """
    Notes what was given, for Qt's
    'QAudioDevicePrivateAllMembersEqual::QAudioDevicePrivateAllMembersEqual(
    const QAudioDevicePrivateAllMembersEqual &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiodeviceprivateallmembersequal.html

    Parameters
    ----------

    other : QAudioDevicePrivateAllMembersEqual
      Passed on as a value: Qt reads the C++
      QAudioDevicePrivateAllMembersEqual, which stays Python's own.
    """
    #  QAudioDevicePrivateAllMembersEqual::
    #      QAudioDevicePrivateAllMembersEqual(const
    #      QAudioDevicePrivateAllMembersEqual &other)
    self._noteCreation(
        QAudioDevicePrivateAllMembersEqual, lambda: Rituals.callFrom(
            'QtMultimedia',
            'ritual_ZN34QAudioDevicePrivateAllMembersEqualC1ERKS_',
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
