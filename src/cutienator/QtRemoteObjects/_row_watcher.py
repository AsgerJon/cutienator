"""
RowWatcher binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means RowWatcher to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList
from . import QRemoteObjectPendingCallWatcher

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject


class RowWatcher(QRemoteObjectPendingCallWatcher):
  """
  The cute side of Qt's RowWatcher: a plain Python object standing in front
  of one C++ RowWatcher.

  It is built on the cute 'QRemoteObjectPendingCallWatcher', as Qt's
  RowWatcher is built on Qt's QRemoteObjectPendingCallWatcher, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's RowWatcher that has a ritual and that Python can
  call so far, 1 name in all: 'metaObject'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's RowWatcher that Python can read are attributes, 3 in all:
  'start', 'end', 'roles'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *RowWatcher::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int RowWatcher::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 2 not a gap; 2 leans on 'RowWatcher.

  What to expect
  --------------

  - The C++ RowWatcher is created at the first use, not by 'RowWatcher(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ RowWatcher.
  - Qt tells when it has removed the C++ RowWatcher. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's RowWatcher that has no cute function yet, '__init__',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'RowWatcher'

  #  A C++ RowWatcher Python makes is of a C++ class of ours, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_RowWatcher'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's RowWatcher, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  start = Field()
  end = Field()
  roles = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @start.GET
  def _getStart(self) -> QList[QtPrivate.ModelIndex]:
    """
    Reads Qt's data member 'QtPrivate::IndexList RowWatcher::start' in place:
    what it gives stands for the member itself, and a change made through it
    changes this RowWatcher. It keeps this object alive while it is held.
    """
    #  reads the data member QtPrivate::IndexList RowWatcher::start
    address = self.uglySide.call('ritual_get_10RowWatcher5start')
    return QList[QtPrivate.ModelIndex]._cuteInside(address, self)

  @end.GET
  def _getEnd(self) -> QList[QtPrivate.ModelIndex]:
    """
    Reads Qt's data member 'QtPrivate::IndexList RowWatcher::end' in place:
    what it gives stands for the member itself, and a change made through it
    changes this RowWatcher. It keeps this object alive while it is held.
    """
    #  reads the data member QtPrivate::IndexList RowWatcher::end
    address = self.uglySide.call('ritual_get_10RowWatcher3end')
    return QList[QtPrivate.ModelIndex]._cuteInside(address, self)

  @roles.GET
  def _getRoles(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> RowWatcher::roles' in place: what it
    gives stands for the member itself, and a change made through it changes
    this RowWatcher. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int> RowWatcher::roles
    address = self.uglySide.call('ritual_get_10RowWatcher5roles')
    return QList[int]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *RowWatcher::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/rowwatcher.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *RowWatcher::metaObject() const
    address = self.uglySide.call('ritual_ZNK10RowWatcher10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @start.SET
  def _setStart(self, value: QList[QtPrivate.ModelIndex]) -> None:
    """
    Writes Qt's data member 'QtPrivate::IndexList RowWatcher::start'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QtPrivate.ModelIndex](value)
    if not isinstance(value, QList[QtPrivate.ModelIndex]):
      raise TypeException('start', value, QList[QtPrivate.ModelIndex])
    #  writes the data member QtPrivate::IndexList RowWatcher::start
    self.uglySide.call('ritual_set_10RowWatcher5start', self._valueOf(value))

  @end.SET
  def _setEnd(self, value: QList[QtPrivate.ModelIndex]) -> None:
    """
    Writes Qt's data member 'QtPrivate::IndexList RowWatcher::end'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QtPrivate.ModelIndex](value)
    if not isinstance(value, QList[QtPrivate.ModelIndex]):
      raise TypeException('end', value, QList[QtPrivate.ModelIndex])
    #  writes the data member QtPrivate::IndexList RowWatcher::end
    self.uglySide.call('ritual_set_10RowWatcher3end', self._valueOf(value))

  @roles.SET
  def _setRoles(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> RowWatcher::roles'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('roles', value, QList[int])
    #  writes the data member QList<int> RowWatcher::roles
    self.uglySide.call('ritual_set_10RowWatcher5roles', self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'RowWatcher::RowWatcher(QtPrivate::IndexList _start,
    QtPrivate::IndexList _end, QList<int> _roles, const
    QRemoteObjectPendingReply<QtPrivate::DataEntries> &reply)': leans on
    'RowWatcher::qt_metacall(QMetaObject::Call, int, void**)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'RowWatcher.__init__' has no cute function yet. Qt's "
        "'RowWatcher::RowWatcher(QtPrivate::IndexList _start, "
        "QtPrivate::IndexList _end, QList<int> _roles, const "
        "QRemoteObjectPendingReply<QtPrivate::DataEntries> &reply)': leans "
        "on 'RowWatcher::qt_metacall(QMetaObject::Call, int, void**)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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
