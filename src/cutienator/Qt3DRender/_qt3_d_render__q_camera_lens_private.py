"""
Qt3DRender::QCameraLensPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qcameralens_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QCameraLensPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QVector3D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVector3D = WAIT['QVector3D']


class QCameraLensPrivate(Qt3DCore.QComponentPrivate):
  """
  The cute side of Qt's Qt3DRender::QCameraLensPrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QCameraLensPrivate.

  It is built on the cute 'Qt3DCore::QComponentPrivate', as Qt's
  Qt3DRender::QCameraLensPrivate is built on Qt's
  Qt3DCore::QComponentPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QCameraLensPrivate that has a ritual and
  that Python can call so far, 6 names in all: 'updateProjectionMatrix',
  'q_func', 'processViewAllResult', 'updatePerpectiveProjection',
  'updateOrthographicProjection', 'updateFrustumProjection'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QCameraLensPrivate that Python can read are attributes, 12 in
  all: 'm_projectionType', 'm_nearPlane', 'm_farPlane', 'm_fieldOfView',
  'm_aspectRatio', 'm_left', 'm_right', 'm_bottom', 'm_top',
  'm_projectionMatrix', 'm_exposure', 'm_pendingViewAllRequest'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCameraLens *Qt3DRender::QCameraLensPrivate::q_func() const':
    takes in Python what 'QCameraLens
    *Qt3DRender::QCameraLensPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QCameraLensPrivate is created at the first use, not
    by 'Qt3DRender::QCameraLensPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QCameraLensPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QCameraLensPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QCameraLensPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_projectionType = Field()
  m_nearPlane = Field()
  m_farPlane = Field()
  m_fieldOfView = Field()
  m_aspectRatio = Field()
  m_left = Field()
  m_right = Field()
  m_bottom = Field()
  m_top = Field()
  m_projectionMatrix = Field()
  m_exposure = Field()
  m_pendingViewAllRequest = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_projectionType.GET
  def _getM_projectionType(self) -> Qt3DRender.QCameraLens.ProjectionType:
    """
    Reads Qt's data member 'Qt3DRender::QCameraLens::ProjectionType
    Qt3DRender::QCameraLensPrivate::m_projectionType'.
    """
    #  reads the data member QCameraLens::ProjectionType
    #      Qt3DRender::QCameraLensPrivate::m_projectionType
    return Qt3DRender.QCameraLens.ProjectionType(self.uglySide.call(
        'ritual_get_10Qt3DRender18QCameraLensPrivate16m_projectionType',
    ))

  @m_nearPlane.GET
  def _getM_nearPlane(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::QCameraLensPrivate::m_nearPlane'.
    """
    #  reads the data member float
    #      Qt3DRender::QCameraLensPrivate::m_nearPlane
    return self.uglySide.call(
        'ritual_get_10Qt3DRender18QCameraLensPrivate11m_nearPlane',
    )

  @m_farPlane.GET
  def _getM_farPlane(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::QCameraLensPrivate::m_farPlane'.
    """
    #  reads the data member float Qt3DRender::QCameraLensPrivate::m_farPlane
    return self.uglySide.call(
        'ritual_get_10Qt3DRender18QCameraLensPrivate10m_farPlane',
    )

  @m_fieldOfView.GET
  def _getM_fieldOfView(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::QCameraLensPrivate::m_fieldOfView'.
    """
    #  reads the data member float
    #      Qt3DRender::QCameraLensPrivate::m_fieldOfView
    return self.uglySide.call(
        'ritual_get_10Qt3DRender18QCameraLensPrivate13m_fieldOfView',
    )

  @m_aspectRatio.GET
  def _getM_aspectRatio(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::QCameraLensPrivate::m_aspectRatio'.
    """
    #  reads the data member float
    #      Qt3DRender::QCameraLensPrivate::m_aspectRatio
    return self.uglySide.call(
        'ritual_get_10Qt3DRender18QCameraLensPrivate13m_aspectRatio',
    )

  @m_left.GET
  def _getM_left(self) -> float:
    """
    Reads Qt's data member 'float Qt3DRender::QCameraLensPrivate::m_left'.
    """
    #  reads the data member float Qt3DRender::QCameraLensPrivate::m_left
    return self.uglySide.call(
        'ritual_get_10Qt3DRender18QCameraLensPrivate6m_left',
    )

  @m_right.GET
  def _getM_right(self) -> float:
    """
    Reads Qt's data member 'float Qt3DRender::QCameraLensPrivate::m_right'.
    """
    #  reads the data member float Qt3DRender::QCameraLensPrivate::m_right
    return self.uglySide.call(
        'ritual_get_10Qt3DRender18QCameraLensPrivate7m_right',
    )

  @m_bottom.GET
  def _getM_bottom(self) -> float:
    """
    Reads Qt's data member 'float Qt3DRender::QCameraLensPrivate::m_bottom'.
    """
    #  reads the data member float Qt3DRender::QCameraLensPrivate::m_bottom
    return self.uglySide.call(
        'ritual_get_10Qt3DRender18QCameraLensPrivate8m_bottom',
    )

  @m_top.GET
  def _getM_top(self) -> float:
    """
    Reads Qt's data member 'float Qt3DRender::QCameraLensPrivate::m_top'.
    """
    #  reads the data member float Qt3DRender::QCameraLensPrivate::m_top
    return self.uglySide.call(
        'ritual_get_10Qt3DRender18QCameraLensPrivate5m_top',
    )

  @m_projectionMatrix.GET
  def _getM_projectionMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    Qt3DRender::QCameraLensPrivate::m_projectionMatrix' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QCameraLensPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QMatrix4x4
    #      Qt3DRender::QCameraLensPrivate::m_projectionMatrix
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender18QCameraLensPrivate18m_projectionMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_exposure.GET
  def _getM_exposure(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::QCameraLensPrivate::m_exposure'.
    """
    #  reads the data member float Qt3DRender::QCameraLensPrivate::m_exposure
    return self.uglySide.call(
        'ritual_get_10Qt3DRender18QCameraLensPrivate10m_exposure',
    )

  @m_pendingViewAllRequest.GET
  def _getM_pendingViewAllRequest(self) -> Qt3DRender.CameraLensRequest:
    """
    Reads Qt's data member 'Qt3DRender::CameraLensRequest
    Qt3DRender::QCameraLensPrivate::m_pendingViewAllRequest' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::QCameraLensPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member CameraLensRequest
    #      Qt3DRender::QCameraLensPrivate::m_pendingViewAllRequest
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender18QCameraLensPrivate23m_pendingViewAllReque'
        'st',
    )
    return Qt3DRender.CameraLensRequest._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_projectionType.SET
  def _setM_projectionType(
      self,
      value: Qt3DRender.QCameraLens.ProjectionType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QCameraLens::ProjectionType
    Qt3DRender::QCameraLensPrivate::m_projectionType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QCameraLens.ProjectionType):
      raise TypeException(
          'm_projectionType', value, Qt3DRender.QCameraLens.ProjectionType)
    #  writes the data member QCameraLens::ProjectionType
    #      Qt3DRender::QCameraLensPrivate::m_projectionType
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QCameraLensPrivate16m_projectionType',
        value.value,
    )

  @m_nearPlane.SET
  def _setM_nearPlane(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QCameraLensPrivate::m_nearPlane'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_nearPlane', value, int, float)
    #  writes the data member float
    #      Qt3DRender::QCameraLensPrivate::m_nearPlane
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QCameraLensPrivate11m_nearPlane', value,
    )

  @m_farPlane.SET
  def _setM_farPlane(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QCameraLensPrivate::m_farPlane'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_farPlane', value, int, float)
    #  writes the data member float
    #      Qt3DRender::QCameraLensPrivate::m_farPlane
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QCameraLensPrivate10m_farPlane', value,
    )

  @m_fieldOfView.SET
  def _setM_fieldOfView(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QCameraLensPrivate::m_fieldOfView'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_fieldOfView', value, int, float)
    #  writes the data member float
    #      Qt3DRender::QCameraLensPrivate::m_fieldOfView
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QCameraLensPrivate13m_fieldOfView', value,
    )

  @m_aspectRatio.SET
  def _setM_aspectRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QCameraLensPrivate::m_aspectRatio'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_aspectRatio', value, int, float)
    #  writes the data member float
    #      Qt3DRender::QCameraLensPrivate::m_aspectRatio
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QCameraLensPrivate13m_aspectRatio', value,
    )

  @m_left.SET
  def _setM_left(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DRender::QCameraLensPrivate::m_left'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_left', value, int, float)
    #  writes the data member float Qt3DRender::QCameraLensPrivate::m_left
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QCameraLensPrivate6m_left', value,
    )

  @m_right.SET
  def _setM_right(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DRender::QCameraLensPrivate::m_right'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_right', value, int, float)
    #  writes the data member float Qt3DRender::QCameraLensPrivate::m_right
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QCameraLensPrivate7m_right', value,
    )

  @m_bottom.SET
  def _setM_bottom(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DRender::QCameraLensPrivate::m_bottom'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_bottom', value, int, float)
    #  writes the data member float Qt3DRender::QCameraLensPrivate::m_bottom
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QCameraLensPrivate8m_bottom', value,
    )

  @m_top.SET
  def _setM_top(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DRender::QCameraLensPrivate::m_top'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_top', value, int, float)
    #  writes the data member float Qt3DRender::QCameraLensPrivate::m_top
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QCameraLensPrivate5m_top', value,
    )

  @m_projectionMatrix.SET
  def _setM_projectionMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    Qt3DRender::QCameraLensPrivate::m_projectionMatrix'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_projectionMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      Qt3DRender::QCameraLensPrivate::m_projectionMatrix
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QCameraLensPrivate18m_projectionMatrix',
        self._valueOf(value),
    )

  @m_exposure.SET
  def _setM_exposure(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QCameraLensPrivate::m_exposure'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_exposure', value, int, float)
    #  writes the data member float
    #      Qt3DRender::QCameraLensPrivate::m_exposure
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QCameraLensPrivate10m_exposure', value,
    )

  @m_pendingViewAllRequest.SET
  def _setM_pendingViewAllRequest(
      self,
      value: Qt3DRender.CameraLensRequest,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::CameraLensRequest
    Qt3DRender::QCameraLensPrivate::m_pendingViewAllRequest'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.CameraLensRequest):
      raise TypeException(
          'm_pendingViewAllRequest', value, Qt3DRender.CameraLensRequest)
    #  writes the data member CameraLensRequest
    #      Qt3DRender::QCameraLensPrivate::m_pendingViewAllRequest
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QCameraLensPrivate23m_pendingViewAllReque'
        'st',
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
    'Qt3DRender::QCameraLensPrivate::QCameraLensPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcameralensprivate.html
    """
    #  Qt3DRender::QCameraLensPrivate::QCameraLensPrivate()
    self._noteCreation(QCameraLensPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender18QCameraLensPrivateC1Ev',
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

  def updateProjectionMatrix(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QCameraLensPrivate::updateProjectionMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcameralensprivate.html
    """
    #  void Qt3DRender::QCameraLensPrivate::updateProjectionMatrix()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender18QCameraLensPrivate22updateProjectionMatrixE'
        'v',
    )

  def q_func(self) -> Optional[Qt3DRender.QCameraLens]:
    """
    Calls Qt's 'QCameraLens *Qt3DRender::QCameraLensPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcameralensprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QCameraLens]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCameraLens *Qt3DRender::QCameraLensPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender18QCameraLensPrivate6q_funcEv',
    )
    return Qt3DRender.QCameraLens._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'], QVector3D, float)
  def processViewAllResult(
      self,
      requestId: Qt3DCore.QNodeId,
      center: QVector3D,
      radius: float,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QCameraLensPrivate::processViewAllResult(Qt3DCore::QNodeId
    requestId, const QVector3D &center, float radius)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcameralensprivate.html

    Parameters
    ----------

    requestId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    center : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    radius : float
      Passed on as it is.
    """
    #  void Qt3DRender::QCameraLensPrivate::processViewAllResult(Qt3DCore::
    #      QNodeId requestId, const QVector3D &center, float radius)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender18QCameraLensPrivate20processViewAllResultEN8'
        'Qt3DCore7QNodeIdERK9QVector3Df',
        self._valueOf(requestId), self._valueOf(center), radius,
    )

  def updatePerpectiveProjection(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QCameraLensPrivate::updatePerpectiveProjection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcameralensprivate.html
    """
    #  void Qt3DRender::QCameraLensPrivate::updatePerpectiveProjection()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender18QCameraLensPrivate26updatePerpectiveProject'
        'ionEv',
    )

  def updateOrthographicProjection(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QCameraLensPrivate::updateOrthographicProjection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcameralensprivate.html
    """
    #  void Qt3DRender::QCameraLensPrivate::updateOrthographicProjection()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender18QCameraLensPrivate28updateOrthographicProje'
        'ctionEv',
    )

  def updateFrustumProjection(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QCameraLensPrivate::updateFrustumProjection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcameralensprivate.html
    """
    #  void Qt3DRender::QCameraLensPrivate::updateFrustumProjection()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender18QCameraLensPrivate23updateFrustumProjection'
        'Ev',
    )
