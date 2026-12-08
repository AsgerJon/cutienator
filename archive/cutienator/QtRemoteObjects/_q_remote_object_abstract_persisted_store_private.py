"""
QRemoteObjectAbstractPersistedStorePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectnode_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectAbstractPersistedStorePrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QRemoteObjectAbstractPersistedStore


class QRemoteObjectAbstractPersistedStorePrivate(QObjectPrivate):
  """
  The cute side of Qt's QRemoteObjectAbstractPersistedStorePrivate: a plain
  Python object standing in front of one C++
  QRemoteObjectAbstractPersistedStorePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QRemoteObjectAbstractPersistedStorePrivate is built on Qt's QObjectPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRemoteObjectAbstractPersistedStorePrivate that has
  a ritual and that Python can call so far, 1 name in all: 'q_func'. It can
  be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectAbstractPersistedStorePrivate::
    ~QRemoteObjectAbstractPersistedStorePrivate()': the destructor: Python
    never removes a C++ QRemoteObjectAbstractPersistedStorePrivate.
  - Qt's 'const QRemoteObjectAbstractPersistedStore
    *QRemoteObjectAbstractPersistedStorePrivate::q_func() const': takes in
    Python what 'QRemoteObjectAbstractPersistedStore
    *QRemoteObjectAbstractPersistedStorePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QRemoteObjectAbstractPersistedStorePrivate is created at the
    first use, not by 'QRemoteObjectAbstractPersistedStorePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRemoteObjectAbstractPersistedStorePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectAbstractPersistedStorePrivate'

  #  A C++ QRemoteObjectAbstractPersistedStorePrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRemoteObjectAbstractPersistedStorePrivate'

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectAbstractPersistedStorePrivate::
    QRemoteObjectAbstractPersistedStorePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectabstractpersistedstoreprivate.html
    """
    #  QRemoteObjectAbstractPersistedStorePrivate::
    #      QRemoteObjectAbstractPersistedStorePrivate()
    self._noteCreation(
        QRemoteObjectAbstractPersistedStorePrivate, lambda: Rituals.callFrom(
            'QtRemoteObjects',
            'ritual_ZN42QRemoteObjectAbstractPersistedStorePrivateC1Ev',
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

  def q_func(self) -> Optional[QRemoteObjectAbstractPersistedStore]:
    """
    Calls Qt's 'QRemoteObjectAbstractPersistedStore
    *QRemoteObjectAbstractPersistedStorePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectabstractpersistedstoreprivate.html

    Returns
    -------

    Optional[QRemoteObjectAbstractPersistedStore]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRemoteObjectAbstractPersistedStore
    #      *QRemoteObjectAbstractPersistedStorePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN42QRemoteObjectAbstractPersistedStorePrivate6q_funcEv',
    )
    from . import QRemoteObjectAbstractPersistedStore
    return QRemoteObjectAbstractPersistedStore._cuteAt(address)
