"""
Qt3DRender::Render::GeometryRendererManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/geometryrenderermanager_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Render::GeometryRendererManager to be private: it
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


class GeometryRendererManager(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::GeometryRendererManager: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::GeometryRendererManager.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::GeometryRendererManager that has
  a ritual and that Python can call so far, 2 names in all:
  'addDirtyGeometryRenderer', 'dirtyGeometryRenderers'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::GeometryRendererManager that Python can read are
  attributes, 2 in all: 'm_dirtyGeometryRenderers',
  'm_geometryRenderersRequiringTriangleRefresh'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::Render::GeometryRendererManager::~GeometryRendererManager(
    )': the destructor: Python never removes a C++
    Qt3DRender::Render::GeometryRendererManager.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::GeometryRendererManager is created at the
    first use, not by 'Qt3DRender::Render::GeometryRendererManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::GeometryRendererManager.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::GeometryRendererManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::GeometryRendererManager,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_dirtyGeometryRenderers = Field()
  m_geometryRenderersRequiringTriangleRefresh = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirtyGeometryRenderers.GET
  def _getM_dirtyGeometryRenderers(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::GeometryRendererManager::m_dirtyGeometryRenderers' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Render::GeometryRendererManager. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::GeometryRendererManager::
    #      m_dirtyGeometryRenderers
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render23GeometryRendererManager24m_dirtyGe'
        'ometryRenderers',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_geometryRenderersRequiringTriangleRefresh.GET
  def _getM_geometryRenderersRequiringTriangleRefresh(
      self,
  ) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::GeometryRendererManager::m_geometryRenderersRequiringTriangleRefresh'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Render::GeometryRendererManager. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::GeometryRendererManager::
    #      m_geometryRenderersRequiringTriangleRefresh
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render23GeometryRendererManager43m_geometr'
        'yRenderersRequiringTriangleRefresh',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirtyGeometryRenderers.SET
  def _setM_dirtyGeometryRenderers(
      self,
      value: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::GeometryRendererManager::m_dirtyGeometryRenderers'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_dirtyGeometryRenderers', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::GeometryRendererManager::
    #      m_dirtyGeometryRenderers
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render23GeometryRendererManager24m_dirtyGe'
        'ometryRenderers',
        self._valueOf(value),
    )

  @m_geometryRenderersRequiringTriangleRefresh.SET
  def _setM_geometryRenderersRequiringTriangleRefresh(
      self,
      value: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::GeometryRendererManager::m_geometryRenderersRequiringTriangleRefresh'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_geometryRenderersRequiringTriangleRefresh', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::GeometryRendererManager::
    #      m_geometryRenderersRequiringTriangleRefresh
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render23GeometryRendererManager43m_geometr'
        'yRenderersRequiringTriangleRefresh',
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
    'Qt3DRender::Render::GeometryRendererManager::GeometryRendererManager()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderermanager.html
    """
    #  Qt3DRender::Render::GeometryRendererManager::GeometryRendererManager()
    self._noteCreation(GeometryRendererManager, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render23GeometryRendererManagerC1Ev',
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
  def addDirtyGeometryRenderer(self, bufferId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::GeometryRendererManager::addDirtyGeometryRenderer(
    Qt3DCore::QNodeId bufferId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderermanager.html

    Parameters
    ----------

    bufferId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::GeometryRendererManager::
    #      addDirtyGeometryRenderer(Qt3DCore::QNodeId bufferId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render23GeometryRendererManager24addDirtyGeo'
        'metryRendererEN8Qt3DCore7QNodeIdE',
        self._valueOf(bufferId),
    )

  def dirtyGeometryRenderers(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::GeometryRendererManager::dirtyGeometryRenderers()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderermanager.html

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId> Qt3DRender::Render::GeometryRendererManager::
    #      dirtyGeometryRenderers()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render23GeometryRendererManager22dirtyGeomet'
        'ryRenderersEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)
