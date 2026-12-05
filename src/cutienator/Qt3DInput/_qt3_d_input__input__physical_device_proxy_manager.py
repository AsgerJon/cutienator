"""
Qt3DInput::Input::PhysicalDeviceProxyManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/inputmanagers_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::Input::PhysicalDeviceProxyManager to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore


class PhysicalDeviceProxyManager(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::Input::PhysicalDeviceProxyManager: a plain
  Python object standing in front of one C++
  Qt3DInput::Input::PhysicalDeviceProxyManager.

  What exists
  -----------

  Every function of Qt's Qt3DInput::Input::PhysicalDeviceProxyManager that
  has a ritual and that Python can call so far, 2 names in all:
  'addPendingProxyToLoad', 'takePendingProxiesToLoad'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::Input::PhysicalDeviceProxyManager that Python can read are
  attributes, 1 in all: 'm_pendingProxies'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DInput::Input::PhysicalDeviceProxyManager is created at the
    first use, not by 'Qt3DInput::Input::PhysicalDeviceProxyManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DInput::Input::PhysicalDeviceProxyManager.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::Input::PhysicalDeviceProxyManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::Input::PhysicalDeviceProxyManager,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_pendingProxies = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pendingProxies.GET
  def _getM_pendingProxies(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DInput::Input::PhysicalDeviceProxyManager::m_pendingProxies' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DInput::Input::PhysicalDeviceProxyManager. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DInput::Input::PhysicalDeviceProxyManager::m_pendingProxies
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input26PhysicalDeviceProxyManager16m_pending'
        'Proxies',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pendingProxies.SET
  def _setM_pendingProxies(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DInput::Input::PhysicalDeviceProxyManager::m_pendingProxies'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_pendingProxies', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DInput::Input::PhysicalDeviceProxyManager::m_pendingProxies
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input26PhysicalDeviceProxyManager16m_pending'
        'Proxies',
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
    'Qt3DInput::Input::PhysicalDeviceProxyManager::
    PhysicalDeviceProxyManager()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxymanager.html
    """
    #  Qt3DInput::Input::PhysicalDeviceProxyManager::
    #      PhysicalDeviceProxyManager()
    self._noteCreation(PhysicalDeviceProxyManager, lambda: Rituals.callFrom(
        'Qt3DInput',
        'ritual_ZN9Qt3DInput5Input26PhysicalDeviceProxyManagerC1Ev',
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
  def addPendingProxyToLoad(self, id: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::PhysicalDeviceProxyManager::addPendingProxyToLoad(
    Qt3DCore::QNodeId id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxymanager.html

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DInput::Input::PhysicalDeviceProxyManager::
    #      addPendingProxyToLoad(Qt3DCore::QNodeId id)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input26PhysicalDeviceProxyManager21addPendingP'
        'roxyToLoadEN8Qt3DCore7QNodeIdE',
        self._valueOf(id),
    )

  def takePendingProxiesToLoad(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DInput::Input::PhysicalDeviceProxyManager::takePendingProxiesToLoad(
    )'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxymanager.html

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId>
    #      Qt3DInput::Input::PhysicalDeviceProxyManager::
    #      takePendingProxiesToLoad()
    address = self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input26PhysicalDeviceProxyManager24takePending'
        'ProxiesToLoadEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)
