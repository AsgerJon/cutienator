"""
Qt3DRender::QRenderAspectPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qrenderaspect_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QRenderAspectPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
  from ..QtGui import QKeyEvent, QMouseEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QKeyEvent = WAIT['QKeyEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRenderAspectPrivate(Qt3DCore.QAbstractAspectPrivate):
  """
  The cute side of Qt's Qt3DRender::QRenderAspectPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QRenderAspectPrivate.

  It is built on the cute 'Qt3DCore::QAbstractAspectPrivate', as Qt's
  Qt3DRender::QRenderAspectPrivate is built on Qt's
  Qt3DCore::QAbstractAspectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QRenderAspectPrivate that has a ritual
  and that Python can call so far, 16 names in all: 'q_func', 'findPrivate',
  'get', 'jobsDone', 'frameDone', 'createNodeManagers', 'onEngineStartup',
  'onEngineAboutToShutdown', 'registerBackendTypes',
  'unregisterBackendTypes', 'loadSceneImporters', 'loadRenderPlugin',
  'loadRendererPlugin', 'processMouseEvent', 'processKeyEvent',
  'configurePlugin'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's Qt3DRender::QRenderAspectPrivate that Python can
  read are attributes, 21 in all: 'm_nodeManagers', 'm_renderer',
  'm_initialized', 'm_renderAfterJobs', 'm_sceneImportersLoaded',
  'm_sceneImporters', 'm_loadedPlugins', 'm_renderPlugins',
  'm_offscreenHelper', 'm_screen', 'm_updateTreeEnabledJob',
  'm_worldTransformJob', 'm_expandBoundingVolumeJob',
  'm_calculateBoundingVolumeJob', 'm_updateWorldBoundingVolumeJob',
  'm_updateSkinningPaletteJob', 'm_updateLevelOfDetailJob',
  'm_updateEntityLayersJob', 'm_pickBoundingVolumeJob', 'm_rayCastingJob',
  'm_submissionType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QRenderAspectPrivate::~QRenderAspectPrivate()': the
    destructor: Python never removes a C++ Qt3DRender::QRenderAspectPrivate.
  - Qt's 'const QRenderAspect *Qt3DRender::QRenderAspectPrivate::q_func()
    const': takes in Python what 'QRenderAspect
    *Qt3DRender::QRenderAspectPrivate::q_func()' takes.
  - Qt's 'void Qt3DRender::QRenderAspectPrivate::registerBackendType(const
    QMetaObject &a0, const Qt3DCore::QBackendNodeMapperPtr &functor)': names
    'Qt3DCore::QBackendNodeMapperPtr', which has no cute class yet.
  - Qt's 'std::vector<Qt3DCore::QAspectJobPtr>
    Qt3DRender::QRenderAspectPrivate::createGeometryRendererJobs() const':
    gives a type Python has no way to take yet.
  - Qt's 'std::vector<Qt3DCore::QAspectJobPtr>
    Qt3DRender::QRenderAspectPrivate::createPreRendererJobs() const': gives a
    type Python has no way to take yet.
  - Qt's 'writes the data member Render::UpdateTreeEnabledJobPtr
    Qt3DRender::QRenderAspectPrivate::m_updateTreeEnabledJob': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member Render::UpdateWorldTransformJobPtr
    Qt3DRender::QRenderAspectPrivate::m_worldTransformJob': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member Render::ExpandBoundingVolumeJobPtr
    Qt3DRender::QRenderAspectPrivate::m_expandBoundingVolumeJob': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member Render::CalculateBoundingVolumeJobPtr
    Qt3DRender::QRenderAspectPrivate::m_calculateBoundingVolumeJob': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member Render::UpdateWorldBoundingVolumeJobPtr
    Qt3DRender::QRenderAspectPrivate::m_updateWorldBoundingVolumeJob': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member Render::UpdateSkinningPaletteJobPtr
    Qt3DRender::QRenderAspectPrivate::m_updateSkinningPaletteJob': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member Render::UpdateLevelOfDetailJobPtr
    Qt3DRender::QRenderAspectPrivate::m_updateLevelOfDetailJob': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member Render::UpdateEntityLayersJobPtr
    Qt3DRender::QRenderAspectPrivate::m_updateEntityLayersJob': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member Render::PickBoundingVolumeJobPtr
    Qt3DRender::QRenderAspectPrivate::m_pickBoundingVolumeJob': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member Render::RayCastingJobPtr
    Qt3DRender::QRenderAspectPrivate::m_rayCastingJob': a data member of a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 23 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ Qt3DRender::QRenderAspectPrivate is created at the first use, not
    by 'Qt3DRender::QRenderAspectPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QRenderAspectPrivate.
  - Each name of Qt's Qt3DRender::QRenderAspectPrivate that has no cute
    function yet, 'createGeometryRendererJobs', 'createPreRendererJobs',
    'createRenderBufferJobs', 'registerBackendType', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DCore.QAspectEngine'])
  @overload(NoneType)
  def findPrivate(
      engine: Optional[Qt3DCore.QAspectEngine],
  ) -> Optional[QRenderAspectPrivate]:
    """
    Calls Qt's 'QRenderAspectPrivate
    *Qt3DRender::QRenderAspectPrivate::findPrivate(Qt3DCore::QAspectEngine
    *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html#findPrivate

    Parameters
    ----------

    engine : Optional[Qt3DCore.QAspectEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QRenderAspectPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRenderAspectPrivate
    #      *Qt3DRender::QRenderAspectPrivate::findPrivate(Qt3DCore::
    #      QAspectEngine *engine)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender20QRenderAspectPrivate11findPrivateEPN8Qt3DCo'
        're13QAspectEngineE',
        CuteMixin._addressOf(engine),
    )
    return QRenderAspectPrivate._cuteAt(address)

  @staticmethod
  @overload(WAIT['Qt3DRender.QRenderAspect'])
  @overload(NoneType)
  def get(
      q: Optional[Qt3DRender.QRenderAspect],
  ) -> Optional[QRenderAspectPrivate]:
    """
    Calls Qt's 'QRenderAspectPrivate
    *Qt3DRender::QRenderAspectPrivate::get(QRenderAspect *q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html#get

    Parameters
    ----------

    q : Optional[Qt3DRender.QRenderAspect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QRenderAspectPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRenderAspectPrivate
    #      *Qt3DRender::QRenderAspectPrivate::get(QRenderAspect *q)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender20QRenderAspectPrivate3getEPNS_13QRenderAspec'
        'tE',
        CuteMixin._addressOf(q),
    )
    return QRenderAspectPrivate._cuteAt(address)

  @staticmethod
  @overload(str)
  def configurePlugin(plugin: str) -> None:
    """
    Calls Qt's 'void Qt3DRender::QRenderAspectPrivate::configurePlugin(const
    QString &plugin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html

    Parameters
    ----------

    plugin : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DRender::QRenderAspectPrivate::configurePlugin(const QString
    #      &plugin)
    Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender20QRenderAspectPrivate15configurePluginERK7QS'
        'tring',
        plugin,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QRenderAspectPrivate'

  #  What C++ makes a Qt3DRender::QRenderAspectPrivate of, unasked, where a
  #  Qt3DRender::QRenderAspectPrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a Qt3DRender::QRenderAspectPrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('Qt3DRender.QRenderAspect.SubmissionType',)

  #  A C++ Qt3DRender::QRenderAspectPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QRenderAspectPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QRenderAspectPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_nodeManagers = Field()
  m_renderer = Field()
  m_initialized = Field()
  m_renderAfterJobs = Field()
  m_sceneImportersLoaded = Field()
  m_sceneImporters = Field()
  m_loadedPlugins = Field()
  m_renderPlugins = Field()
  m_offscreenHelper = Field()
  m_screen = Field()
  m_updateTreeEnabledJob = Field()
  m_worldTransformJob = Field()
  m_expandBoundingVolumeJob = Field()
  m_calculateBoundingVolumeJob = Field()
  m_updateWorldBoundingVolumeJob = Field()
  m_updateSkinningPaletteJob = Field()
  m_updateLevelOfDetailJob = Field()
  m_updateEntityLayersJob = Field()
  m_pickBoundingVolumeJob = Field()
  m_rayCastingJob = Field()
  m_submissionType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_nodeManagers.GET
  def _getM_nodeManagers(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Reads Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::QRenderAspectPrivate::m_nodeManagers'.
    """
    #  reads the data member Render::NodeManagers *
    #      Qt3DRender::QRenderAspectPrivate::m_nodeManagers
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate14m_nodeManagers',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Qt3DRender.Render.AbstractRenderer]:
    """
    Reads Qt's data member 'Qt3DRender::Render::AbstractRenderer *
    Qt3DRender::QRenderAspectPrivate::m_renderer'.
    """
    #  reads the data member Render::AbstractRenderer *
    #      Qt3DRender::QRenderAspectPrivate::m_renderer
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate10m_renderer',
    )
    return Qt3DRender.Render.AbstractRenderer._cuteAt(address)

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QRenderAspectPrivate::m_initialized'.
    """
    #  reads the data member bool
    #      Qt3DRender::QRenderAspectPrivate::m_initialized
    return self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate13m_initialized',
    )

  @m_renderAfterJobs.GET
  def _getM_renderAfterJobs(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QRenderAspectPrivate::m_renderAfterJobs'.
    """
    #  reads the data member const bool
    #      Qt3DRender::QRenderAspectPrivate::m_renderAfterJobs
    return self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate17m_renderAfterJobs',
    )

  @m_sceneImportersLoaded.GET
  def _getM_sceneImportersLoaded(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QRenderAspectPrivate::m_sceneImportersLoaded'.
    """
    #  reads the data member bool
    #      Qt3DRender::QRenderAspectPrivate::m_sceneImportersLoaded
    return self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate22m_sceneImportersLoa'
        'ded',
    )

  @m_sceneImporters.GET
  def _getM_sceneImporters(self) -> QList[Qt3DRender.QSceneImporter]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QSceneImporter *>
    Qt3DRender::QRenderAspectPrivate::m_sceneImporters' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QRenderAspectPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QSceneImporter *>
    #      Qt3DRender::QRenderAspectPrivate::m_sceneImporters
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate16m_sceneImporters',
    )
    return QList[Qt3DRender.QSceneImporter]._cuteInside(address, self)

  @m_loadedPlugins.GET
  def _getM_loadedPlugins(self) -> QStringList:
    """
    Reads Qt's data member 'QList<QString>
    Qt3DRender::QRenderAspectPrivate::m_loadedPlugins' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QRenderAspectPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QString>
    #      Qt3DRender::QRenderAspectPrivate::m_loadedPlugins
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate15m_loadedPlugins',
    )
    return QStringList._cuteInside(address, self)

  @m_renderPlugins.GET
  def _getM_renderPlugins(self) -> QList[Qt3DRender.Render.QRenderPlugin]:
    """
    Reads Qt's data member 'QList<Qt3DRender::Render::QRenderPlugin *>
    Qt3DRender::QRenderAspectPrivate::m_renderPlugins' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QRenderAspectPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<Render::QRenderPlugin *>
    #      Qt3DRender::QRenderAspectPrivate::m_renderPlugins
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate15m_renderPlugins',
    )
    return QList[Qt3DRender.Render.QRenderPlugin]._cuteInside(address, self)

  @m_offscreenHelper.GET
  def _getM_offscreenHelper(
      self,
  ) -> Optional[Qt3DRender.Render.OffscreenSurfaceHelper]:
    """
    Reads Qt's data member 'Qt3DRender::Render::OffscreenSurfaceHelper *
    Qt3DRender::QRenderAspectPrivate::m_offscreenHelper'.
    """
    #  reads the data member Render::OffscreenSurfaceHelper *
    #      Qt3DRender::QRenderAspectPrivate::m_offscreenHelper
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate17m_offscreenHelper',
    )
    return Qt3DRender.Render.OffscreenSurfaceHelper._cuteAt(address)

  @m_screen.GET
  def _getM_screen(self) -> Optional[QScreen]:
    """
    Reads Qt's data member 'QScreen *
    Qt3DRender::QRenderAspectPrivate::m_screen'.
    """
    #  reads the data member QScreen *
    #      Qt3DRender::QRenderAspectPrivate::m_screen
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate8m_screen',
    )
    from ..QtGui import QScreen
    return QScreen._cuteAt(address)

  @m_updateTreeEnabledJob.GET
  def _getM_updateTreeEnabledJob(
      self,
  ) -> Optional[Qt3DRender.Render.UpdateTreeEnabledJob]:
    """
    Reads Qt's data member 'Qt3DRender::Render::UpdateTreeEnabledJobPtr
    Qt3DRender::QRenderAspectPrivate::m_updateTreeEnabledJob'.
    """
    #  reads the data member Render::UpdateTreeEnabledJobPtr
    #      Qt3DRender::QRenderAspectPrivate::m_updateTreeEnabledJob
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate22m_updateTreeEnabled'
        'Job',
    )
    return Qt3DRender.Render.UpdateTreeEnabledJob._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_Update'
            'TreeEnabledJob'))

  @m_worldTransformJob.GET
  def _getM_worldTransformJob(
      self,
  ) -> Optional[Qt3DRender.Render.UpdateWorldTransformJob]:
    """
    Reads Qt's data member 'Qt3DRender::Render::UpdateWorldTransformJobPtr
    Qt3DRender::QRenderAspectPrivate::m_worldTransformJob'.
    """
    #  reads the data member Render::UpdateWorldTransformJobPtr
    #      Qt3DRender::QRenderAspectPrivate::m_worldTransformJob
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate19m_worldTransformJob',
    )
    return Qt3DRender.Render.UpdateWorldTransformJob._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_Update'
            'WorldTransformJob'))

  @m_expandBoundingVolumeJob.GET
  def _getM_expandBoundingVolumeJob(
      self,
  ) -> Optional[Qt3DRender.Render.ExpandBoundingVolumeJob]:
    """
    Reads Qt's data member 'Qt3DRender::Render::ExpandBoundingVolumeJobPtr
    Qt3DRender::QRenderAspectPrivate::m_expandBoundingVolumeJob'.
    """
    #  reads the data member Render::ExpandBoundingVolumeJobPtr
    #      Qt3DRender::QRenderAspectPrivate::m_expandBoundingVolumeJob
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate25m_expandBoundingVol'
        'umeJob',
    )
    return Qt3DRender.Render.ExpandBoundingVolumeJob._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_Expand'
            'BoundingVolumeJob'))

  @m_calculateBoundingVolumeJob.GET
  def _getM_calculateBoundingVolumeJob(
      self,
  ) -> Optional[Qt3DRender.Render.CalculateBoundingVolumeJob]:
    """
    Reads Qt's data member 'Qt3DRender::Render::CalculateBoundingVolumeJobPtr
    Qt3DRender::QRenderAspectPrivate::m_calculateBoundingVolumeJob'.
    """
    #  reads the data member Render::CalculateBoundingVolumeJobPtr
    #      Qt3DRender::QRenderAspectPrivate::m_calculateBoundingVolumeJob
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate28m_calculateBounding'
        'VolumeJob',
    )
    return Qt3DRender.Render.CalculateBoundingVolumeJob._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_Calcul'
            'ateBoundingVolumeJob'))

  @m_updateWorldBoundingVolumeJob.GET
  def _getM_updateWorldBoundingVolumeJob(
      self,
  ) -> Optional[Qt3DRender.Render.UpdateWorldBoundingVolumeJob]:
    """
    Reads Qt's data member
    'Qt3DRender::Render::UpdateWorldBoundingVolumeJobPtr
    Qt3DRender::QRenderAspectPrivate::m_updateWorldBoundingVolumeJob'.
    """
    #  reads the data member Render::UpdateWorldBoundingVolumeJobPtr
    #      Qt3DRender::QRenderAspectPrivate::m_updateWorldBoundingVolumeJob
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate30m_updateWorldBoundi'
        'ngVolumeJob',
    )
    return Qt3DRender.Render.UpdateWorldBoundingVolumeJob._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_Update'
            'WorldBoundingVolumeJob'))

  @m_updateSkinningPaletteJob.GET
  def _getM_updateSkinningPaletteJob(
      self,
  ) -> Optional[Qt3DRender.Render.UpdateSkinningPaletteJob]:
    """
    Reads Qt's data member 'Qt3DRender::Render::UpdateSkinningPaletteJobPtr
    Qt3DRender::QRenderAspectPrivate::m_updateSkinningPaletteJob'.
    """
    #  reads the data member Render::UpdateSkinningPaletteJobPtr
    #      Qt3DRender::QRenderAspectPrivate::m_updateSkinningPaletteJob
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate26m_updateSkinningPal'
        'etteJob',
    )
    return Qt3DRender.Render.UpdateSkinningPaletteJob._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_Update'
            'SkinningPaletteJob'))

  @m_updateLevelOfDetailJob.GET
  def _getM_updateLevelOfDetailJob(
      self,
  ) -> Optional[Qt3DRender.Render.UpdateLevelOfDetailJob]:
    """
    Reads Qt's data member 'Qt3DRender::Render::UpdateLevelOfDetailJobPtr
    Qt3DRender::QRenderAspectPrivate::m_updateLevelOfDetailJob'.
    """
    #  reads the data member Render::UpdateLevelOfDetailJobPtr
    #      Qt3DRender::QRenderAspectPrivate::m_updateLevelOfDetailJob
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate24m_updateLevelOfDeta'
        'ilJob',
    )
    return Qt3DRender.Render.UpdateLevelOfDetailJob._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_Update'
            'LevelOfDetailJob'))

  @m_updateEntityLayersJob.GET
  def _getM_updateEntityLayersJob(
      self,
  ) -> Optional[Qt3DRender.Render.UpdateEntityLayersJob]:
    """
    Reads Qt's data member 'Qt3DRender::Render::UpdateEntityLayersJobPtr
    Qt3DRender::QRenderAspectPrivate::m_updateEntityLayersJob'.
    """
    #  reads the data member Render::UpdateEntityLayersJobPtr
    #      Qt3DRender::QRenderAspectPrivate::m_updateEntityLayersJob
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate23m_updateEntityLayer'
        'sJob',
    )
    return Qt3DRender.Render.UpdateEntityLayersJob._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_Update'
            'EntityLayersJob'))

  @m_pickBoundingVolumeJob.GET
  def _getM_pickBoundingVolumeJob(
      self,
  ) -> Optional[Qt3DRender.Render.PickBoundingVolumeJob]:
    """
    Reads Qt's data member 'Qt3DRender::Render::PickBoundingVolumeJobPtr
    Qt3DRender::QRenderAspectPrivate::m_pickBoundingVolumeJob'.
    """
    #  reads the data member Render::PickBoundingVolumeJobPtr
    #      Qt3DRender::QRenderAspectPrivate::m_pickBoundingVolumeJob
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate23m_pickBoundingVolum'
        'eJob',
    )
    return Qt3DRender.Render.PickBoundingVolumeJob._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_PickBo'
            'undingVolumeJob'))

  @m_rayCastingJob.GET
  def _getM_rayCastingJob(self) -> Optional[Qt3DRender.Render.RayCastingJob]:
    """
    Reads Qt's data member 'Qt3DRender::Render::RayCastingJobPtr
    Qt3DRender::QRenderAspectPrivate::m_rayCastingJob'.
    """
    #  reads the data member Render::RayCastingJobPtr
    #      Qt3DRender::QRenderAspectPrivate::m_rayCastingJob
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate15m_rayCastingJob',
    )
    return Qt3DRender.Render.RayCastingJob._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QRenderAspectPrivate__qsp_Qt3DRender_Render_RayCas'
            'tingJob'))

  @m_submissionType.GET
  def _getM_submissionType(self) -> Qt3DRender.QRenderAspect.SubmissionType:
    """
    Reads Qt's data member 'Qt3DRender::QRenderAspect::SubmissionType
    Qt3DRender::QRenderAspectPrivate::m_submissionType'.
    """
    #  reads the data member QRenderAspect::SubmissionType
    #      Qt3DRender::QRenderAspectPrivate::m_submissionType
    return Qt3DRender.QRenderAspect.SubmissionType(self.uglySide.call(
        'ritual_get_10Qt3DRender20QRenderAspectPrivate16m_submissionType',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_nodeManagers.SET
  def _setM_nodeManagers(
      self,
      value: Qt3DRender.Render.NodeManagers,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::QRenderAspectPrivate::m_nodeManagers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_nodeManagers', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member Render::NodeManagers *
    #      Qt3DRender::QRenderAspectPrivate::m_nodeManagers
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QRenderAspectPrivate14m_nodeManagers',
        self._addressOf(value),
    )

  @m_renderer.SET
  def _setM_renderer(
      self,
      value: Qt3DRender.Render.AbstractRenderer,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::AbstractRenderer *
    Qt3DRender::QRenderAspectPrivate::m_renderer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.AbstractRenderer, NoneType)):
      raise TypeException(
          'm_renderer', value, Qt3DRender.Render.AbstractRenderer, NoneType)
    #  writes the data member Render::AbstractRenderer *
    #      Qt3DRender::QRenderAspectPrivate::m_renderer
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QRenderAspectPrivate10m_renderer',
        self._addressOf(value),
    )

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QRenderAspectPrivate::m_initialized'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QRenderAspectPrivate::m_initialized
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QRenderAspectPrivate13m_initialized',
        value,
    )

  @m_sceneImportersLoaded.SET
  def _setM_sceneImportersLoaded(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QRenderAspectPrivate::m_sceneImportersLoaded'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_sceneImportersLoaded', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QRenderAspectPrivate::m_sceneImportersLoaded
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QRenderAspectPrivate22m_sceneImportersLoa'
        'ded',
        value,
    )

  @m_sceneImporters.SET
  def _setM_sceneImporters(
      self,
      value: QList[Qt3DRender.QSceneImporter],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QSceneImporter *>
    Qt3DRender::QRenderAspectPrivate::m_sceneImporters'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QSceneImporter](value)
    if not isinstance(value, QList[Qt3DRender.QSceneImporter]):
      raise TypeException(
          'm_sceneImporters', value, QList[Qt3DRender.QSceneImporter])
    #  writes the data member QList<QSceneImporter *>
    #      Qt3DRender::QRenderAspectPrivate::m_sceneImporters
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QRenderAspectPrivate16m_sceneImporters',
        self._valueOf(value),
    )

  @m_loadedPlugins.SET
  def _setM_loadedPlugins(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QList<QString>
    Qt3DRender::QRenderAspectPrivate::m_loadedPlugins'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_loadedPlugins', value, QStringList)
    #  writes the data member QList<QString>
    #      Qt3DRender::QRenderAspectPrivate::m_loadedPlugins
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QRenderAspectPrivate15m_loadedPlugins',
        self._valueOf(value),
    )

  @m_renderPlugins.SET
  def _setM_renderPlugins(
      self,
      value: QList[Qt3DRender.Render.QRenderPlugin],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::Render::QRenderPlugin *>
    Qt3DRender::QRenderAspectPrivate::m_renderPlugins'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.Render.QRenderPlugin](value)
    if not isinstance(value, QList[Qt3DRender.Render.QRenderPlugin]):
      raise TypeException(
          'm_renderPlugins', value, QList[Qt3DRender.Render.QRenderPlugin])
    #  writes the data member QList<Render::QRenderPlugin *>
    #      Qt3DRender::QRenderAspectPrivate::m_renderPlugins
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QRenderAspectPrivate15m_renderPlugins',
        self._valueOf(value),
    )

  @m_offscreenHelper.SET
  def _setM_offscreenHelper(
      self,
      value: Qt3DRender.Render.OffscreenSurfaceHelper,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::OffscreenSurfaceHelper *
    Qt3DRender::QRenderAspectPrivate::m_offscreenHelper'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.OffscreenSurfaceHelper, NoneType)):
      raise TypeException(
          'm_offscreenHelper', value, Qt3DRender.Render.OffscreenSurfaceHelper, NoneType)
    #  writes the data member Render::OffscreenSurfaceHelper *
    #      Qt3DRender::QRenderAspectPrivate::m_offscreenHelper
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QRenderAspectPrivate17m_offscreenHelper',
        self._addressOf(value),
    )

  @m_screen.SET
  def _setM_screen(self, value: QScreen) -> None:
    """
    Writes Qt's data member 'QScreen *
    Qt3DRender::QRenderAspectPrivate::m_screen'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QScreen
    if not isinstance(value, (QScreen, NoneType)):
      raise TypeException('m_screen', value, QScreen, NoneType)
    #  writes the data member QScreen *
    #      Qt3DRender::QRenderAspectPrivate::m_screen
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QRenderAspectPrivate8m_screen',
        self._addressOf(value),
    )

  @m_submissionType.SET
  def _setM_submissionType(
      self,
      value: Qt3DRender.QRenderAspect.SubmissionType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderAspect::SubmissionType
    Qt3DRender::QRenderAspectPrivate::m_submissionType'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QRenderAspect.SubmissionType):
      raise TypeException(
          'm_submissionType', value, Qt3DRender.QRenderAspect.SubmissionType)
    #  writes the data member QRenderAspect::SubmissionType
    #      Qt3DRender::QRenderAspectPrivate::m_submissionType
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QRenderAspectPrivate16m_submissionType',
        value.value,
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

  @overload(Qt3DRender.QRenderAspect.SubmissionType)
  def __init__(
      self,
      submissionType: Qt3DRender.QRenderAspect.SubmissionType,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QRenderAspectPrivate::QRenderAspectPrivate(QRenderAspect::
    SubmissionType submissionType)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html

    Parameters
    ----------

    submissionType : Qt3DRender.QRenderAspect.SubmissionType
      Passed on as its number.
    """
    #  Qt3DRender::QRenderAspectPrivate::QRenderAspectPrivate(
    #      QRenderAspect::SubmissionType submissionType)
    self._noteCreation(QRenderAspectPrivate, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender20QRenderAspectPrivateC1ENS_13QRenderAspect14'
        'SubmissionTypeE',
        submissionType.value,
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

  def q_func(self) -> Optional[Qt3DRender.QRenderAspect]:
    """
    Calls Qt's 'QRenderAspect *Qt3DRender::QRenderAspectPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QRenderAspect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRenderAspect *Qt3DRender::QRenderAspectPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender20QRenderAspectPrivate6q_funcEv',
    )
    return Qt3DRender.QRenderAspect._cuteAt(address)

  def jobsDone(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::QRenderAspectPrivate::jobsDone()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html#jobsDone
    """
    #  void Qt3DRender::QRenderAspectPrivate::jobsDone()
    ritual = 'ritual_ZN10Qt3DRender20QRenderAspectPrivate8jobsDoneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10Qt3DRender20QRenderAspectPrivate8jobsDoneEv'
    self.uglySide.call(ritual)

  def frameDone(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::QRenderAspectPrivate::frameDone()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html#frameDone
    """
    #  void Qt3DRender::QRenderAspectPrivate::frameDone()
    ritual = 'ritual_ZN10Qt3DRender20QRenderAspectPrivate9frameDoneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10Qt3DRender20QRenderAspectPrivate9frameDoneEv'
    self.uglySide.call(ritual)

  def createNodeManagers(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::QRenderAspectPrivate::createNodeManagers()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html
    """
    #  void Qt3DRender::QRenderAspectPrivate::createNodeManagers()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender20QRenderAspectPrivate18createNodeManagersEv',
    )

  def onEngineStartup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::QRenderAspectPrivate::onEngineStartup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html
    """
    #  void Qt3DRender::QRenderAspectPrivate::onEngineStartup()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender20QRenderAspectPrivate15onEngineStartupEv',
    )

  def onEngineAboutToShutdown(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QRenderAspectPrivate::onEngineAboutToShutdown()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html
    """
    #  void Qt3DRender::QRenderAspectPrivate::onEngineAboutToShutdown()
    ritual = (
        'ritual_ZN10Qt3DRender20QRenderAspectPrivate23onEngineAboutToShutdo'
        'wnEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender20QRenderAspectPrivate23onEngineAboutTo'
          'ShutdownEv')
    self.uglySide.call(ritual)

  def registerBackendTypes(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QRenderAspectPrivate::registerBackendTypes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html
    """
    #  void Qt3DRender::QRenderAspectPrivate::registerBackendTypes()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender20QRenderAspectPrivate20registerBackendTypesE'
        'v',
    )

  def unregisterBackendTypes(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QRenderAspectPrivate::unregisterBackendTypes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html
    """
    #  void Qt3DRender::QRenderAspectPrivate::unregisterBackendTypes()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender20QRenderAspectPrivate22unregisterBackendType'
        'sEv',
    )

  def loadSceneImporters(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::QRenderAspectPrivate::loadSceneImporters()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html
    """
    #  void Qt3DRender::QRenderAspectPrivate::loadSceneImporters()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender20QRenderAspectPrivate18loadSceneImportersEv',
    )

  @overload(str)
  def loadRenderPlugin(self, pluginName: str) -> None:
    """
    Calls Qt's 'void Qt3DRender::QRenderAspectPrivate::loadRenderPlugin(const
    QString &pluginName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html

    Parameters
    ----------

    pluginName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DRender::QRenderAspectPrivate::loadRenderPlugin(const QString
    #      &pluginName)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender20QRenderAspectPrivate16loadRenderPluginERK7Q'
        'String',
        pluginName,
    )

  def loadRendererPlugin(
      self,
  ) -> Optional[Qt3DRender.Render.AbstractRenderer]:
    """
    Calls Qt's 'Render::AbstractRenderer
    *Qt3DRender::QRenderAspectPrivate::loadRendererPlugin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html

    Returns
    -------

    Optional[Qt3DRender.Render.AbstractRenderer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Render::AbstractRenderer
    #      *Qt3DRender::QRenderAspectPrivate::loadRendererPlugin()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender20QRenderAspectPrivate18loadRendererPluginEv',
    )
    return Qt3DRender.Render.AbstractRenderer._cuteAt(address)

  @overload(QObject, QMouseEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QMouseEvent)
  @overload(NoneType, NoneType)
  def processMouseEvent(
      self,
      obj: Optional[QObject],
      event: Optional[QMouseEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::QRenderAspectPrivate::processMouseEvent(QObject *obj,
    QMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool Qt3DRender::QRenderAspectPrivate::processMouseEvent(QObject *obj,
    #      QMouseEvent *event)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender20QRenderAspectPrivate17processMouseEventEP7Q'
        'ObjectP11QMouseEvent',
        self._addressOf(obj, 'QObject'), self._addressOf(event),
    )

  @overload(QObject, QKeyEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QKeyEvent)
  @overload(NoneType, NoneType)
  def processKeyEvent(
      self,
      obj: Optional[QObject],
      event: Optional[QKeyEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::QRenderAspectPrivate::processKeyEvent(QObject *obj, QKeyEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspectprivate.html

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool Qt3DRender::QRenderAspectPrivate::processKeyEvent(QObject *obj,
    #      QKeyEvent *event)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender20QRenderAspectPrivate15processKeyEventEP7QOb'
        'jectP9QKeyEvent',
        self._addressOf(obj, 'QObject'), self._addressOf(event),
    )

  @staticmethod
  def createGeometryRendererJobs(*__, **_) -> Never:
    """
    Qt's 'std::vector<Qt3DCore::QAspectJobPtr>
    Qt3DRender::QRenderAspectPrivate::createGeometryRendererJobs() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.QRenderAspectPrivate.createGeometryRendererJobs' has "
        "no cute function yet. Qt's 'std::vector<Qt3DCore::QAspectJobPtr> "
        "Qt3DRender::QRenderAspectPrivate::createGeometryRendererJobs() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def createPreRendererJobs(*__, **_) -> Never:
    """
    Qt's 'std::vector<Qt3DCore::QAspectJobPtr>
    Qt3DRender::QRenderAspectPrivate::createPreRendererJobs() const': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.QRenderAspectPrivate.createPreRendererJobs' has no "
        "cute function yet. Qt's 'std::vector<Qt3DCore::QAspectJobPtr> "
        "Qt3DRender::QRenderAspectPrivate::createPreRendererJobs() const': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def createRenderBufferJobs(*__, **_) -> Never:
    """
    Qt's 'std::vector<Qt3DCore::QAspectJobPtr>
    Qt3DRender::QRenderAspectPrivate::createRenderBufferJobs() const': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'Qt3DRender.QRenderAspectPrivate.createRenderBufferJobs' has no "
        "cute function yet. Qt's 'std::vector<Qt3DCore::QAspectJobPtr> "
        "Qt3DRender::QRenderAspectPrivate::createRenderBufferJobs() const': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def registerBackendType(*__, **_) -> Never:
    """
    Qt's 'void Qt3DRender::QRenderAspectPrivate::registerBackendType(const
    QMetaObject &a0, const Qt3DCore::QBackendNodeMapperPtr &functor)': names
    'Qt3DCore::QBackendNodeMapperPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.QRenderAspectPrivate.registerBackendType' has no cute "
        "function yet. Qt's 'void "
        "Qt3DRender::QRenderAspectPrivate::registerBackendType(const "
        "QMetaObject &a0, const Qt3DCore::QBackendNodeMapperPtr &functor)': "
        "names 'Qt3DCore::QBackendNodeMapperPtr', which has no cute class "
        "yet.")
