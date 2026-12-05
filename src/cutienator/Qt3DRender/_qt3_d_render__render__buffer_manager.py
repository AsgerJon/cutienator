"""
Qt3DRender::Render::BufferManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/buffermanager_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::BufferManager to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore


class BufferManager(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::BufferManager: a plain Python
  object standing in front of one C++ Qt3DRender::Render::BufferManager.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::BufferManager that has a ritual
  and that Python can call so far, 5 names in all: 'addDirtyBuffer',
  'takeDirtyBuffers', 'addBufferReference', 'removeBufferReference',
  'takeBuffersToRelease'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Qt3DRender::Render::BufferManager that
  Python can read are attributes, 1 in all: 'm_dirtyBuffers'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::BufferManager::~BufferManager()': the
    destructor: Python never removes a C++ Qt3DRender::Render::BufferManager.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::BufferManager is created at the first use,
    not by 'Qt3DRender::Render::BufferManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::BufferManager.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::BufferManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::BufferManager, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_dirtyBuffers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirtyBuffers.GET
  def _getM_dirtyBuffers(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::BufferManager::m_dirtyBuffers' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::BufferManager. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::BufferManager::m_dirtyBuffers
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render13BufferManager14m_dirtyBuffers',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirtyBuffers.SET
  def _setM_dirtyBuffers(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::BufferManager::m_dirtyBuffers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_dirtyBuffers', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::BufferManager::m_dirtyBuffers
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render13BufferManager14m_dirtyBuffers',
        self._valueOf(value),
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
    'Qt3DRender::Render::BufferManager::BufferManager()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-buffermanager.html#BufferManager
    """
    #  Qt3DRender::Render::BufferManager::BufferManager()
    self._noteCreation(BufferManager, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render13BufferManagerC1Ev',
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

  @overload(WAIT['Qt3DCore.QNodeId'])
  def addDirtyBuffer(self, bufferId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::BufferManager::addDirtyBuffer(Qt3DCore::QNodeId
    bufferId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-buffermanager.html

    Parameters
    ----------

    bufferId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::BufferManager::addDirtyBuffer(Qt3DCore::
    #      QNodeId bufferId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render13BufferManager14addDirtyBufferEN8Qt3D'
        'Core7QNodeIdE',
        self._valueOf(bufferId),
    )

  def takeDirtyBuffers(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::BufferManager::takeDirtyBuffers()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-buffermanager.html

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::BufferManager::takeDirtyBuffers()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render13BufferManager16takeDirtyBuffersEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def addBufferReference(self, bufferId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::BufferManager::addBufferReference(Qt3DCore::QNodeId
    bufferId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-buffermanager.html

    Parameters
    ----------

    bufferId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::BufferManager::addBufferReference(Qt3DCore::
    #      QNodeId bufferId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render13BufferManager18addBufferReferenceEN8'
        'Qt3DCore7QNodeIdE',
        self._valueOf(bufferId),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def removeBufferReference(self, bufferId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::BufferManager::removeBufferReference(Qt3DCore::
    QNodeId bufferId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-buffermanager.html

    Parameters
    ----------

    bufferId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::BufferManager::removeBufferReference(
    #      Qt3DCore::QNodeId bufferId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render13BufferManager21removeBufferReference'
        'EN8Qt3DCore7QNodeIdE',
        self._valueOf(bufferId),
    )

  def takeBuffersToRelease(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::BufferManager::takeBuffersToRelease()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-buffermanager.html

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::BufferManager::takeBuffersToRelease()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render13BufferManager20takeBuffersToReleaseE'
        'v',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)
