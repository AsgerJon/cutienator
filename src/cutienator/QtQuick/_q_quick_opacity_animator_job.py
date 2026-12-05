"""
QQuickOpacityAnimatorJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanimatorjob_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickOpacityAnimatorJob to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQuickAnimatorJob

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickOpacityAnimatorJob(QQuickAnimatorJob):
  """
  The cute side of Qt's QQuickOpacityAnimatorJob: a plain Python object
  standing in front of one C++ QQuickOpacityAnimatorJob.

  It is built on the cute 'QQuickAnimatorJob', as Qt's
  QQuickOpacityAnimatorJob is built on Qt's QQuickAnimatorJob, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickOpacityAnimatorJob that has a ritual and that
  Python can call so far, 4 names in all: 'invalidate', 'updateCurrentTime',
  'writeBack', 'postSync'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickOpacityAnimatorJob that Python
  can read are attributes, 1 in all: 'm_opacityNode'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQuickOpacityAnimatorJob is created at the first use, not by
    'QQuickOpacityAnimatorJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickOpacityAnimatorJob.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickOpacityAnimatorJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickOpacityAnimatorJob, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_opacityNode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_opacityNode.GET
  def _getM_opacityNode(self) -> Optional[QSGOpacityNode]:
    """
    Reads Qt's data member 'QSGOpacityNode *
    QQuickOpacityAnimatorJob::m_opacityNode'.
    """
    #  reads the data member QSGOpacityNode *
    #      QQuickOpacityAnimatorJob::m_opacityNode
    address = self.uglySide.call(
        'ritual_get_24QQuickOpacityAnimatorJob13m_opacityNode',
    )
    from . import QSGOpacityNode
    return QSGOpacityNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_opacityNode.SET
  def _setM_opacityNode(self, value: QSGOpacityNode) -> None:
    """
    Writes Qt's data member 'QSGOpacityNode *
    QQuickOpacityAnimatorJob::m_opacityNode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSGOpacityNode
    if not isinstance(value, (QSGOpacityNode, NoneType)):
      raise TypeException('m_opacityNode', value, QSGOpacityNode, NoneType)
    #  writes the data member QSGOpacityNode *
    #      QQuickOpacityAnimatorJob::m_opacityNode
    self.uglySide.call(
        'ritual_set_24QQuickOpacityAnimatorJob13m_opacityNode',
        self._addressOf(value),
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
    Notes what was given, for Qt's
    'QQuickOpacityAnimatorJob::QQuickOpacityAnimatorJob()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickopacityanimatorjob.html
    """
    #  QQuickOpacityAnimatorJob::QQuickOpacityAnimatorJob()
    self._noteCreation(QQuickOpacityAnimatorJob, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN24QQuickOpacityAnimatorJobC1Ev',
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

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QQuickOpacityAnimatorJob::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickopacityanimatorjob.html#invalidate
    """
    #  void QQuickOpacityAnimatorJob::invalidate()
    ritual = 'ritual_ZN24QQuickOpacityAnimatorJob10invalidateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuickOpacityAnimatorJob10invalidateEv'
    self.uglySide.call(ritual)

  @overload(int)
  def updateCurrentTime(self, time: int) -> None:
    """
    Calls Qt's 'void QQuickOpacityAnimatorJob::updateCurrentTime(int time)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickopacityanimatorjob.html#updateCurrentTime

    Parameters
    ----------

    time : int
      Passed on as it is.
    """
    #  void QQuickOpacityAnimatorJob::updateCurrentTime(int time)
    ritual = 'ritual_ZN24QQuickOpacityAnimatorJob17updateCurrentTimeEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuickOpacityAnimatorJob17updateCurrentTimeEi'
    self.uglySide.call(ritual, time)

  def writeBack(self) -> None:
    """
    Calls Qt's 'void QQuickOpacityAnimatorJob::writeBack()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickopacityanimatorjob.html#writeBack
    """
    #  void QQuickOpacityAnimatorJob::writeBack()
    ritual = 'ritual_ZN24QQuickOpacityAnimatorJob9writeBackEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuickOpacityAnimatorJob9writeBackEv'
    self.uglySide.call(ritual)

  def postSync(self) -> None:
    """
    Calls Qt's 'void QQuickOpacityAnimatorJob::postSync()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickopacityanimatorjob.html#postSync
    """
    #  void QQuickOpacityAnimatorJob::postSync()
    ritual = 'ritual_ZN24QQuickOpacityAnimatorJob8postSyncEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuickOpacityAnimatorJob8postSyncEv'
    self.uglySide.call(ritual)
