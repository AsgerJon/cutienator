"""
Qt3DRender::Render::AbstractPickingJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/abstractpickingjob_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::AbstractPickingJob to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject, QPoint, QRect, QRectF, QSize
  from ..QtGui import QMatrix4x4
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QObject = WAIT['QObject']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AbstractPickingJob(Qt3DCore.QAspectJob):
  """
  The cute side of Qt's Qt3DRender::Render::AbstractPickingJob: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::AbstractPickingJob.

  It is built on the cute 'Qt3DCore::QAspectJob', as Qt's
  Qt3DRender::Render::AbstractPickingJob is built on Qt's
  Qt3DCore::QAspectJob, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::AbstractPickingJob that has a
  ritual and that Python can call so far, 9 names in all: 'setRoot',
  'setFrameGraphRoot', 'setRenderSettings', 'setManagers', 'runHelper',
  'intersectionRay', 'run', 'windowViewport', 'rayForViewportAndCamera'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's Qt3DRender::Render::AbstractPickingJob that Python can read are
  attributes, 5 in all: 'm_manager', 'm_node', 'm_frameGraphRoot',
  'm_renderSettings', 'm_oneEnabledAtLeast'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::AbstractPickingJob is created at the first
    use, not by 'Qt3DRender::Render::AbstractPickingJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::AbstractPickingJob.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QPoint, QMatrix4x4, QMatrix4x4, QRect)
  def intersectionRay(
      pos: QPoint,
      viewMatrix: QMatrix4x4,
      projectionMatrix: QMatrix4x4,
      viewport: QRect,
  ) -> Qt3DRender.RayCasting.QRay3D:
    """
    Calls Qt's 'RayCasting::QRay3D
    Qt3DRender::Render::AbstractPickingJob::intersectionRay(const QPoint
    &pos, const Matrix4x4 &viewMatrix, const Matrix4x4 &projectionMatrix,
    const QRect &viewport)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractpickingjob.html

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    viewMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    projectionMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    viewport : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    Qt3DRender.RayCasting.QRay3D
      A new cute Qt3DRender::RayCasting::QRay3D around the copy Qt gave back.
      Python owns it.
    """
    #  RayCasting::QRay3D
    #      Qt3DRender::Render::AbstractPickingJob::intersectionRay(const
    #      QPoint &pos, const Matrix4x4 &viewMatrix, const Matrix4x4
    #      &projectionMatrix, const QRect &viewport)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render18AbstractPickingJob15intersectionRayE'
        'RK6QPointRK10QMatrix4x4S7_RK5QRect',
        CuteMixin._valueOf(pos), CuteMixin._valueOf(viewMatrix),
        CuteMixin._valueOf(projectionMatrix), CuteMixin._valueOf(viewport),
    )
    return Qt3DRender.RayCasting.QRay3D._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::AbstractPickingJob'

  #  What C++ makes a Qt3DRender::Render::AbstractPickingJob of, unasked,
  #  where a Qt3DRender::Render::AbstractPickingJob is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a Qt3DRender::Render::AbstractPickingJob is
  #  taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('Qt3DCore.QAspectJobPrivate',)

  #  A C++ Qt3DRender::Render::AbstractPickingJob Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_AbstractPickingJob'

  #  The functions Qt calls itself that
  #  Qt3DRender::Render::AbstractPickingJob is the first to declare. A class
  #  of a program built on it can write one anew, and Qt then calls that. For
  #  each name: the key C++ knows the function by, what it gives, and what it
  #  takes.
  __virtual_functions__ = {
      'runHelper': (
          ('_ZN10Qt3DRender6Render18AbstractPickingJob9runHelperEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::AbstractPickingJob, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_manager = Field()
  m_node = Field()
  m_frameGraphRoot = Field()
  m_renderSettings = Field()
  m_oneEnabledAtLeast = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.GET
  def _getM_manager(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Reads Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::AbstractPickingJob::m_manager'.
    """
    #  reads the data member NodeManagers *
    #      Qt3DRender::Render::AbstractPickingJob::m_manager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render18AbstractPickingJob9m_manager',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  @m_node.GET
  def _getM_node(self) -> Optional[Qt3DRender.Render.Entity]:
    """
    Reads Qt's data member 'Qt3DRender::Render::Entity *
    Qt3DRender::Render::AbstractPickingJob::m_node'.
    """
    #  reads the data member Entity *
    #      Qt3DRender::Render::AbstractPickingJob::m_node
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render18AbstractPickingJob6m_node',
    )
    return Qt3DRender.Render.Entity._cuteAt(address)

  @m_frameGraphRoot.GET
  def _getM_frameGraphRoot(
      self,
  ) -> Optional[Qt3DRender.Render.FrameGraphNode]:
    """
    Reads Qt's data member 'Qt3DRender::Render::FrameGraphNode *
    Qt3DRender::Render::AbstractPickingJob::m_frameGraphRoot'.
    """
    #  reads the data member FrameGraphNode *
    #      Qt3DRender::Render::AbstractPickingJob::m_frameGraphRoot
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render18AbstractPickingJob16m_frameGraphRo'
        'ot',
    )
    return Qt3DRender.Render.FrameGraphNode._cuteAt(address)

  @m_renderSettings.GET
  def _getM_renderSettings(
      self,
  ) -> Optional[Qt3DRender.Render.RenderSettings]:
    """
    Reads Qt's data member 'Qt3DRender::Render::RenderSettings *
    Qt3DRender::Render::AbstractPickingJob::m_renderSettings'.
    """
    #  reads the data member RenderSettings *
    #      Qt3DRender::Render::AbstractPickingJob::m_renderSettings
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render18AbstractPickingJob16m_renderSettin'
        'gs',
    )
    return Qt3DRender.Render.RenderSettings._cuteAt(address)

  @m_oneEnabledAtLeast.GET
  def _getM_oneEnabledAtLeast(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::AbstractPickingJob::m_oneEnabledAtLeast'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::AbstractPickingJob::m_oneEnabledAtLeast
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render18AbstractPickingJob19m_oneEnabledAt'
        'Least',
    )

  @overload(QSize, QRectF)
  def windowViewport(self, area: QSize, relativeViewport: QRectF) -> QRect:
    """
    Calls Qt's 'QRect
    Qt3DRender::Render::AbstractPickingJob::windowViewport(const QSize &area,
    const QRectF &relativeViewport) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractpickingjob.html

    Parameters
    ----------

    area : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    relativeViewport : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect Qt3DRender::Render::AbstractPickingJob::windowViewport(const
    #      QSize &area, const QRectF &relativeViewport) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render18AbstractPickingJob14windowViewportE'
        'RK5QSizeRK6QRectF',
        self._valueOf(area), self._valueOf(relativeViewport),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(
      WAIT['Qt3DRender.Render.PickingUtils.ViewportCameraAreaDetails'],
      QObject, QPoint,
  )
  @overload(
      WAIT['Qt3DRender.Render.PickingUtils.ViewportCameraAreaDetails'],
      NoneType, QPoint,
  )
  def rayForViewportAndCamera(
      self,
      vca: Qt3DRender.Render.PickingUtils.ViewportCameraAreaDetails,
      eventSource: Optional[QObject],
      pos: QPoint,
  ) -> Qt3DRender.RayCasting.QRay3D:
    """
    Calls Qt's 'RayCasting::QRay3D
    Qt3DRender::Render::AbstractPickingJob::rayForViewportAndCamera(const
    PickingUtils::ViewportCameraAreaDetails &vca, QObject *eventSource, const
    QPoint &pos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractpickingjob.html

    Parameters
    ----------

    vca : Qt3DRender.Render.PickingUtils.ViewportCameraAreaDetails
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails, which
      stays Python's own.

    eventSource : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    Qt3DRender.RayCasting.QRay3D
      A new cute Qt3DRender::RayCasting::QRay3D around the copy Qt gave back.
      Python owns it.
    """
    #  RayCasting::QRay3D
    #      Qt3DRender::Render::AbstractPickingJob::rayForViewportAndCamera(
    #      const PickingUtils::ViewportCameraAreaDetails &vca, QObject
    #      *eventSource, const QPoint &pos) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render18AbstractPickingJob23rayForViewportA'
        'ndCameraERKNS0_12PickingUtils25ViewportCameraAreaDetailsEP7QObject'
        'RK6QPoint',
        self._valueOf(vca), self._addressOf(eventSource, 'QObject'),
        self._valueOf(pos),
    )
    return Qt3DRender.RayCasting.QRay3D._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.SET
  def _setM_manager(self, value: Qt3DRender.Render.NodeManagers) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::AbstractPickingJob::m_manager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member NodeManagers *
    #      Qt3DRender::Render::AbstractPickingJob::m_manager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render18AbstractPickingJob9m_manager',
        self._addressOf(value),
    )

  @m_node.SET
  def _setM_node(self, value: Qt3DRender.Render.Entity) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::Entity *
    Qt3DRender::Render::AbstractPickingJob::m_node'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.Entity, NoneType)):
      raise TypeException(
          'm_node', value, Qt3DRender.Render.Entity, NoneType)
    #  writes the data member Entity *
    #      Qt3DRender::Render::AbstractPickingJob::m_node
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render18AbstractPickingJob6m_node',
        self._addressOf(value),
    )

  @m_frameGraphRoot.SET
  def _setM_frameGraphRoot(
      self,
      value: Qt3DRender.Render.FrameGraphNode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::FrameGraphNode *
    Qt3DRender::Render::AbstractPickingJob::m_frameGraphRoot'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.FrameGraphNode, NoneType)):
      raise TypeException(
          'm_frameGraphRoot', value, Qt3DRender.Render.FrameGraphNode, NoneType)
    #  writes the data member FrameGraphNode *
    #      Qt3DRender::Render::AbstractPickingJob::m_frameGraphRoot
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render18AbstractPickingJob16m_frameGraphRo'
        'ot',
        self._addressOf(value),
    )

  @m_renderSettings.SET
  def _setM_renderSettings(
      self,
      value: Qt3DRender.Render.RenderSettings,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::RenderSettings *
    Qt3DRender::Render::AbstractPickingJob::m_renderSettings'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.RenderSettings, NoneType)):
      raise TypeException(
          'm_renderSettings', value, Qt3DRender.Render.RenderSettings, NoneType)
    #  writes the data member RenderSettings *
    #      Qt3DRender::Render::AbstractPickingJob::m_renderSettings
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render18AbstractPickingJob16m_renderSettin'
        'gs',
        self._addressOf(value),
    )

  @m_oneEnabledAtLeast.SET
  def _setM_oneEnabledAtLeast(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::AbstractPickingJob::m_oneEnabledAtLeast'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_oneEnabledAtLeast', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::AbstractPickingJob::m_oneEnabledAtLeast
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render18AbstractPickingJob19m_oneEnabledAt'
        'Least',
        value,
    )

  @overload(WAIT['Qt3DRender.Render.Entity'])
  @overload(NoneType)
  def setRoot(self, root: Optional[Qt3DRender.Render.Entity]) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::AbstractPickingJob::setRoot(Entity
    *root)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractpickingjob.html#setRoot

    Parameters
    ----------

    root : Optional[Qt3DRender.Render.Entity]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::AbstractPickingJob::setRoot(Entity *root)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18AbstractPickingJob7setRootEPNS0_6Ent'
        'ityE',
        self._addressOf(root),
    )

  @overload(WAIT['Qt3DRender.Render.FrameGraphNode'])
  @overload(NoneType)
  def setFrameGraphRoot(
      self,
      frameGraphRoot: Optional[Qt3DRender.Render.FrameGraphNode],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::AbstractPickingJob::setFrameGraphRoot(FrameGraphNode
    *frameGraphRoot)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractpickingjob.html

    Parameters
    ----------

    frameGraphRoot : Optional[Qt3DRender.Render.FrameGraphNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::AbstractPickingJob::setFrameGraphRoot(
    #      FrameGraphNode *frameGraphRoot)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18AbstractPickingJob17setFrameGraphRoo'
        'tEPNS0_14FrameGraphNodeE',
        self._addressOf(frameGraphRoot),
    )

  @overload(WAIT['Qt3DRender.Render.RenderSettings'])
  @overload(NoneType)
  def setRenderSettings(
      self,
      settings: Optional[Qt3DRender.Render.RenderSettings],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::AbstractPickingJob::setRenderSettings(RenderSettings
    *settings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractpickingjob.html

    Parameters
    ----------

    settings : Optional[Qt3DRender.Render.RenderSettings]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::AbstractPickingJob::setRenderSettings(
    #      RenderSettings *settings)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18AbstractPickingJob17setRenderSetting'
        'sEPNS0_14RenderSettingsE',
        self._addressOf(settings),
    )

  @overload(WAIT['Qt3DRender.Render.NodeManagers'])
  @overload(NoneType)
  def setManagers(
      self,
      manager: Optional[Qt3DRender.Render.NodeManagers],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::AbstractPickingJob::setManagers(NodeManagers
    *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractpickingjob.html

    Parameters
    ----------

    manager : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::AbstractPickingJob::setManagers(NodeManagers
    #      *manager)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18AbstractPickingJob11setManagersEPNS0'
        '_12NodeManagersE',
        self._addressOf(manager),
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
    'Qt3DRender::Render::AbstractPickingJob::AbstractPickingJob()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractpickingjob.html
    """
    #  Qt3DRender::Render::AbstractPickingJob::AbstractPickingJob()
    self._noteCreation(AbstractPickingJob, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render18AbstractPickingJobC1Ev',
    ))

  @overload(WAIT['Qt3DCore.QAspectJobPrivate'])
  def __init__(self, dd: Qt3DCore.QAspectJobPrivate) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::AbstractPickingJob::AbstractPickingJob(Qt3DCore::
    QAspectJobPrivate &dd)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractpickingjob.html

    Parameters
    ----------

    dd : Qt3DCore.QAspectJobPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  Qt3DRender::Render::AbstractPickingJob::AbstractPickingJob(
    #      Qt3DCore::QAspectJobPrivate &dd)
    self._noteCreation(AbstractPickingJob, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render18AbstractPickingJobC1ERN8Qt3DCore17QA'
        'spectJobPrivateE',
        self._addressOf(dd),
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

  @abstract
  def runHelper(self) -> bool:
    """
    Qt's 'bool Qt3DRender::Render::AbstractPickingJob::runHelper()', an
    abstract method: a class built on AbstractPickingJob writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractpickingjob.html
    """

  def run(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::AbstractPickingJob::run()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-abstractpickingjob.html#run
    """
    #  void Qt3DRender::Render::AbstractPickingJob::run()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18AbstractPickingJob3runEv',
    )
