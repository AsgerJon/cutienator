"""
QQuick3DParticleSystemUpdate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlesystem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleSystemUpdate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QAbstractAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DParticleSystemUpdate(QAbstractAnimation):
  """
  The cute side of Qt's QQuick3DParticleSystemUpdate: a plain Python object
  standing in front of one C++ QQuick3DParticleSystemUpdate.

  It is built on the cute 'QAbstractAnimation', as Qt's
  QQuick3DParticleSystemUpdate is built on Qt's QAbstractAnimation, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DParticleSystemUpdate that has a ritual and
  that Python can call so far, 4 names in all: 'metaObject', 'setDirty',
  'updateCurrentTime', 'duration'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QQuick3DParticleSystemUpdate that Python can read are attributes, 2 in
  all: 'm_system', 'm_dirty'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DParticleSystemUpdate::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QQuick3DParticleSystemUpdate::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 2 not a gap; 1 leans on
  'QQuick3DParticleSystemUpdate; 1 leans on 'vtable for
  QQuick3DParticleSystemUpdate', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QQuick3DParticleSystemUpdate is created at the first use, not by
    'QQuick3DParticleSystemUpdate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DParticleSystemUpdate.
  - Qt tells when it has removed the C++ QQuick3DParticleSystemUpdate. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DParticleSystemUpdate that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleSystemUpdate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleSystemUpdate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_system = Field()
  m_dirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_system.GET
  def _getM_system(self) -> Optional[QQuick3DParticleSystem]:
    """
    Reads Qt's data member 'QQuick3DParticleSystem *
    QQuick3DParticleSystemUpdate::m_system'.
    """
    #  reads the data member QQuick3DParticleSystem *
    #      QQuick3DParticleSystemUpdate::m_system
    address = self.uglySide.call(
        'ritual_get_28QQuick3DParticleSystemUpdate8m_system',
    )
    from . import QQuick3DParticleSystem
    return QQuick3DParticleSystem._cuteAt(address)

  @m_dirty.GET
  def _getM_dirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DParticleSystemUpdate::m_dirty'.
    """
    #  reads the data member bool QQuick3DParticleSystemUpdate::m_dirty
    return self.uglySide.call(
        'ritual_get_28QQuick3DParticleSystemUpdate7m_dirty',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DParticleSystemUpdate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystemupdate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DParticleSystemUpdate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK28QQuick3DParticleSystemUpdate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def duration(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleSystemUpdate::duration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystemupdate.html#duration
    """
    #  int QQuick3DParticleSystemUpdate::duration() const
    ritual = 'ritual_ZNK28QQuick3DParticleSystemUpdate8durationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK28QQuick3DParticleSystemUpdate8durationEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_system.SET
  def _setM_system(self, value: QQuick3DParticleSystem) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleSystem *
    QQuick3DParticleSystemUpdate::m_system'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DParticleSystem
    if not isinstance(value, (QQuick3DParticleSystem, NoneType)):
      raise TypeException(
          'm_system', value, QQuick3DParticleSystem, NoneType)
    #  writes the data member QQuick3DParticleSystem *
    #      QQuick3DParticleSystemUpdate::m_system
    self.uglySide.call(
        'ritual_set_28QQuick3DParticleSystemUpdate8m_system',
        self._addressOf(value),
    )

  @m_dirty.SET
  def _setM_dirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DParticleSystemUpdate::m_dirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirty', value, bool)
    #  writes the data member bool QQuick3DParticleSystemUpdate::m_dirty
    self.uglySide.call(
        'ritual_set_28QQuick3DParticleSystemUpdate7m_dirty', value,
    )

  @overload(bool)
  def setDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystemUpdate::setDirty(bool dirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystemupdate.html#setDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleSystemUpdate::setDirty(bool dirty)
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleSystemUpdate8setDirtyEb', dirty,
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
    Qt's 'QQuick3DParticleSystemUpdate::QQuick3DParticleSystemUpdate(
    QQuick3DParticleSystem *system)': leans on 'vtable for
    QQuick3DParticleSystemUpdate', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DParticleSystemUpdate.__init__' has no cute function yet. "
        "Qt's "
        "'QQuick3DParticleSystemUpdate::QQuick3DParticleSystemUpdate(QQuick3"
        "DParticleSystem *system)': leans on 'vtable for "
        "QQuick3DParticleSystemUpdate', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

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

  @overload(int)
  def updateCurrentTime(self, t: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystemUpdate::updateCurrentTime(int t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystemupdate.html

    Parameters
    ----------

    t : int
      Passed on as it is.
    """
    #  void QQuick3DParticleSystemUpdate::updateCurrentTime(int t)
    ritual = 'ritual_ZN28QQuick3DParticleSystemUpdate17updateCurrentTimeEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QQuick3DParticleSystemUpdate17updateCurrentTimeEi')
    self.uglySide.call(ritual, t)
