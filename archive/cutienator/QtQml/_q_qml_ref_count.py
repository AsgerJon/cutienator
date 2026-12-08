"""
QQmlRefCount binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlrefcount_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlRefCount to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QQmlRefCount(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlRefCount: a plain Python object standing in front
  of one C++ QQmlRefCount.

  What exists
  -----------

  Every function of Qt's QQmlRefCount that has a ritual and that Python can
  call so far, 2 names in all: 'addref', 'count'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QQmlRefCount that Python
  can read are attributes, 1 in all: 'refCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlRefCount::~QQmlRefCount()': the destructor: Python never
    removes a C++ QQmlRefCount.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QQmlRefCount is created at the first use, not by
    'QQmlRefCount(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlRefCount.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlRefCount'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlRefCount, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  refCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @refCount.GET
  def _getRefCount(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QQmlRefCount::refCount' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQmlRefCount. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QQmlRefCount::refCount
    address = self.uglySide.call('ritual_get_12QQmlRefCount8refCount')
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  def count(self) -> int:
    """
    Calls Qt's 'int QQmlRefCount::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlrefcount.html#count
    """
    #  int QQmlRefCount::count() const
    return self.uglySide.call('ritual_ZNK12QQmlRefCount5countEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @refCount.SET
  def _setRefCount(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QQmlRefCount::refCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('refCount', value, QAtomicInt)
    #  writes the data member QAtomicInt QQmlRefCount::refCount
    self.uglySide.call(
        'ritual_set_12QQmlRefCount8refCount', self._valueOf(value),
    )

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
    Notes what was given, for Qt's 'QQmlRefCount::QQmlRefCount()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlrefcount.html#QQmlRefCount
    """
    #  QQmlRefCount::QQmlRefCount()
    self._noteCreation(QQmlRefCount, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN12QQmlRefCountC1Ev',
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

  def addref(self) -> None:
    """
    Calls Qt's 'void QQmlRefCount::addref() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlrefcount.html#addref
    """
    #  void QQmlRefCount::addref() const
    self.uglySide.call('ritual_ZNK12QQmlRefCount6addrefEv')
