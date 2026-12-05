"""
QEventLoopPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qeventloop_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QEventLoopPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QEventLoop


class QEventLoopPrivate(QObjectPrivate):
  """
  The cute side of Qt's QEventLoopPrivate: a plain Python object standing in
  front of one C++ QEventLoopPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QEventLoopPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QEventLoopPrivate that has a ritual and that Python
  can call so far, 3 names in all: 'q_func', 'ref', 'deref'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QEventLoopPrivate that Python can read are attributes, 4 in all:
  'quitLockRef', 'exit', 'returnCode', 'inExec'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QEventLoop *QEventLoopPrivate::q_func() const': takes in
    Python what 'QEventLoop *QEventLoopPrivate::q_func()' takes.
  - Qt's 'QEventLoopPrivate::~QEventLoopPrivate()': the destructor: Python
    never removes a C++ QEventLoopPrivate.

  What to expect
  --------------

  - The C++ QEventLoopPrivate is created at the first use, not by
    'QEventLoopPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QEventLoopPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QEventLoopPrivate'

  #  A C++ QEventLoopPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QEventLoopPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QEventLoopPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  quitLockRef = Field()
  exit = Field()
  returnCode = Field()
  inExec = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @quitLockRef.GET
  def _getQuitLockRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QEventLoopPrivate::quitLockRef' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QEventLoopPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QAtomicInt QEventLoopPrivate::quitLockRef
    address = self.uglySide.call(
        'ritual_get_17QEventLoopPrivate11quitLockRef',
    )
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @exit.GET
  def _getExit(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QEventLoopPrivate::exit' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QEventLoopPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QAtomicInt QEventLoopPrivate::exit
    address = self.uglySide.call('ritual_get_17QEventLoopPrivate4exit')
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @returnCode.GET
  def _getReturnCode(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QEventLoopPrivate::returnCode' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QEventLoopPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QAtomicInt QEventLoopPrivate::returnCode
    address = self.uglySide.call(
        'ritual_get_17QEventLoopPrivate10returnCode',
    )
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @inExec.GET
  def _getInExec(self) -> bool:
    """
    Reads Qt's data member 'bool QEventLoopPrivate::inExec'.
    """
    #  reads the data member bool QEventLoopPrivate::inExec
    return self.uglySide.call('ritual_get_17QEventLoopPrivate6inExec')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @quitLockRef.SET
  def _setQuitLockRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QEventLoopPrivate::quitLockRef'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('quitLockRef', value, QAtomicInt)
    #  writes the data member QAtomicInt QEventLoopPrivate::quitLockRef
    self.uglySide.call(
        'ritual_set_17QEventLoopPrivate11quitLockRef', self._valueOf(value),
    )

  @exit.SET
  def _setExit(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QEventLoopPrivate::exit'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('exit', value, QAtomicInt)
    #  writes the data member QAtomicInt QEventLoopPrivate::exit
    self.uglySide.call(
        'ritual_set_17QEventLoopPrivate4exit', self._valueOf(value),
    )

  @returnCode.SET
  def _setReturnCode(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QEventLoopPrivate::returnCode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('returnCode', value, QAtomicInt)
    #  writes the data member QAtomicInt QEventLoopPrivate::returnCode
    self.uglySide.call(
        'ritual_set_17QEventLoopPrivate10returnCode', self._valueOf(value),
    )

  @inExec.SET
  def _setInExec(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QEventLoopPrivate::inExec'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inExec', value, bool)
    #  writes the data member bool QEventLoopPrivate::inExec
    self.uglySide.call('ritual_set_17QEventLoopPrivate6inExec', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QEventLoopPrivate::QEventLoopPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventloopprivate.html#QEventLoopPrivate
    """
    #  QEventLoopPrivate::QEventLoopPrivate()
    self._noteCreation(QEventLoopPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QEventLoopPrivateC1Ev',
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

  def q_func(self) -> Optional[QEventLoop]:
    """
    Calls Qt's 'QEventLoop *QEventLoopPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qeventloopprivate.html#q_func

    Returns
    -------

    Optional[QEventLoop]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QEventLoop *QEventLoopPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QEventLoopPrivate6q_funcEv')
    from . import QEventLoop
    return QEventLoop._cuteAt(address)

  def ref(self) -> None:
    """
    Calls Qt's 'void QEventLoopPrivate::ref()'.

    Qt's own words: https://doc.qt.io/qt-6/qeventloopprivate.html#ref
    """
    #  void QEventLoopPrivate::ref()
    self.uglySide.call('ritual_ZN17QEventLoopPrivate3refEv')

  def deref(self) -> None:
    """
    Calls Qt's 'void QEventLoopPrivate::deref()'.

    Qt's own words: https://doc.qt.io/qt-6/qeventloopprivate.html#deref
    """
    #  void QEventLoopPrivate::deref()
    self.uglySide.call('ritual_ZN17QEventLoopPrivate5derefEv')
