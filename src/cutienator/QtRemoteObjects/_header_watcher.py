"""
HeaderWatcher binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means HeaderWatcher to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QList
from . import QRemoteObjectPendingCallWatcher

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject


class HeaderWatcher(QRemoteObjectPendingCallWatcher):
  """
  The cute side of Qt's HeaderWatcher: a plain Python object standing in
  front of one C++ HeaderWatcher.

  It is built on the cute 'QRemoteObjectPendingCallWatcher', as Qt's
  HeaderWatcher is built on Qt's QRemoteObjectPendingCallWatcher, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's HeaderWatcher that has a ritual and that Python can
  call so far, 1 name in all: 'metaObject'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's HeaderWatcher that Python can read are attributes, 2 in
  all: 'sections', 'roles'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *HeaderWatcher::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int HeaderWatcher::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'reads the data member QList<Qt::Orientation>
    HeaderWatcher::orientations': a list of the enum 'Qt::Orientation', which
    no class declares, so no class has the rituals of its list.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 2 not a gap; 2 leans on 'HeaderWatcher.

  What to expect
  --------------

  - The C++ HeaderWatcher is created at the first use, not by
    'HeaderWatcher(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ HeaderWatcher.
  - Qt tells when it has removed the C++ HeaderWatcher. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's HeaderWatcher that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'HeaderWatcher'

  #  A C++ HeaderWatcher Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_HeaderWatcher'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's HeaderWatcher, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  sections = Field()
  roles = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sections.GET
  def _getSections(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> HeaderWatcher::sections' in place:
    what it gives stands for the member itself, and a change made through it
    changes this HeaderWatcher. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int> HeaderWatcher::sections
    address = self.uglySide.call('ritual_get_13HeaderWatcher8sections')
    return QList[int]._cuteInside(address, self)

  @roles.GET
  def _getRoles(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> HeaderWatcher::roles' in place: what
    it gives stands for the member itself, and a change made through it
    changes this HeaderWatcher. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int> HeaderWatcher::roles
    address = self.uglySide.call('ritual_get_13HeaderWatcher5roles')
    return QList[int]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *HeaderWatcher::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/headerwatcher.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *HeaderWatcher::metaObject() const
    address = self.uglySide.call('ritual_ZNK13HeaderWatcher10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sections.SET
  def _setSections(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> HeaderWatcher::sections'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('sections', value, QList[int])
    #  writes the data member QList<int> HeaderWatcher::sections
    self.uglySide.call(
        'ritual_set_13HeaderWatcher8sections', self._valueOf(value),
    )

  @roles.SET
  def _setRoles(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> HeaderWatcher::roles'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('roles', value, QList[int])
    #  writes the data member QList<int> HeaderWatcher::roles
    self.uglySide.call(
        'ritual_set_13HeaderWatcher5roles', self._valueOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'HeaderWatcher::HeaderWatcher(QList<Qt::Orientation> _orientations,
    QList<int> _sections, QList<int> _roles, const
    QRemoteObjectPendingReply<QVariantList> &reply)': leans on
    'HeaderWatcher::qt_metacall(QMetaObject::Call, int, void**)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'HeaderWatcher.__init__' has no cute function yet. Qt's "
        "'HeaderWatcher::HeaderWatcher(QList<Qt::Orientation> "
        "_orientations, QList<int> _sections, QList<int> _roles, const "
        "QRemoteObjectPendingReply<QVariantList> &reply)': leans on "
        "'HeaderWatcher::qt_metacall(QMetaObject::Call, int, void**)', "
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
