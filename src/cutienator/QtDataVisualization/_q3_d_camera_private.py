"""
Q3DCameraPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/q3dcamera_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Q3DCameraPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject
from . import Q3DCamera

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QMatrix4x4, QVector3D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Q3DCameraPrivate(QObject):
  """
  The cute side of Qt's Q3DCameraPrivate: a plain Python object standing in
  front of one C++ Q3DCameraPrivate.

  It is built on the cute 'QObject', as Qt's Q3DCameraPrivate is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Q3DCameraPrivate that has a ritual and that Python
  can call so far, 18 names in all: 'metaObject', 'sync', 'setXRotation',
  'setYRotation', 'minXRotation', 'minYRotation', 'maxXRotation',
  'maxYRotation', 'viewMatrix', 'isViewMatrixAutoUpdateEnabled',
  'setBaseOrientation', 'calculatePositionRelativeToCamera',
  'minXRotationChanged', 'minYRotationChanged', 'maxXRotationChanged',
  'maxYRotationChanged', 'viewMatrixChanged', 'viewMatrixAutoUpdateChanged'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's Q3DCameraPrivate that Python
  can read are attributes, 18 in all: 'q_ptr', 'm_actualTarget', 'm_up',
  'm_viewMatrix', 'm_isViewMatrixUpdateActive', 'm_xRotation', 'm_yRotation',
  'm_minXRotation', 'm_minYRotation', 'm_maxXRotation', 'm_maxYRotation',
  'm_zoomLevel', 'm_minZoomLevel', 'm_maxZoomLevel', 'm_wrapXRotation',
  'm_wrapYRotation', 'm_activePreset', 'm_requestedTarget'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Q3DCameraPrivate::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int Q3DCameraPrivate::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'Q3DCameraPrivate::~Q3DCameraPrivate()': the destructor: Python
    never removes a C++ Q3DCameraPrivate.

  What has no ritual
  ------------------

  11 of the 32 functions Qt declares: 9 leans on 'Q3DCameraPrivate; 2 not a
  gap.

  What to expect
  --------------

  - The C++ Q3DCameraPrivate is created at the first use, not by
    'Q3DCameraPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Q3DCameraPrivate.
  - Qt tells when it has removed the C++ Q3DCameraPrivate. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's Q3DCameraPrivate that has no cute function yet,
    '__init__', 'setMaxXRotation', 'setMaxYRotation', 'setMinXRotation',
    'setMinYRotation', 'setViewMatrix', 'setViewMatrixAutoUpdateEnabled',
    'updateViewMatrix', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Q3DCameraPrivate'
  #  The signals Qt declares in Q3DCameraPrivate, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'minXRotationChanged', 'minYRotationChanged', 'maxXRotationChanged',
      'maxYRotationChanged', 'viewMatrixChanged',
      'viewMatrixAutoUpdateChanged',
  )

  #  A C++ Q3DCameraPrivate Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Q3DCameraPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Q3DCameraPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_actualTarget = Field()
  m_up = Field()
  m_viewMatrix = Field()
  m_isViewMatrixUpdateActive = Field()
  m_xRotation = Field()
  m_yRotation = Field()
  m_minXRotation = Field()
  m_minYRotation = Field()
  m_maxXRotation = Field()
  m_maxYRotation = Field()
  m_zoomLevel = Field()
  m_minZoomLevel = Field()
  m_maxZoomLevel = Field()
  m_wrapXRotation = Field()
  m_wrapYRotation = Field()
  m_activePreset = Field()
  m_requestedTarget = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[Q3DCamera]:
    """
    Reads Qt's data member 'Q3DCamera * Q3DCameraPrivate::q_ptr'.
    """
    #  reads the data member Q3DCamera * Q3DCameraPrivate::q_ptr
    address = self.uglySide.call('ritual_get_16Q3DCameraPrivate5q_ptr')
    return Q3DCamera._cuteAt(address)

  @m_actualTarget.GET
  def _getM_actualTarget(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Q3DCameraPrivate::m_actualTarget' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Q3DCameraPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D Q3DCameraPrivate::m_actualTarget
    address = self.uglySide.call(
        'ritual_get_16Q3DCameraPrivate14m_actualTarget',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_up.GET
  def _getM_up(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Q3DCameraPrivate::m_up' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Q3DCameraPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D Q3DCameraPrivate::m_up
    address = self.uglySide.call('ritual_get_16Q3DCameraPrivate4m_up')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_viewMatrix.GET
  def _getM_viewMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 Q3DCameraPrivate::m_viewMatrix' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Q3DCameraPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMatrix4x4 Q3DCameraPrivate::m_viewMatrix
    address = self.uglySide.call(
        'ritual_get_16Q3DCameraPrivate12m_viewMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_isViewMatrixUpdateActive.GET
  def _getM_isViewMatrixUpdateActive(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DCameraPrivate::m_isViewMatrixUpdateActive'.
    """
    #  reads the data member bool
    #      Q3DCameraPrivate::m_isViewMatrixUpdateActive
    return self.uglySide.call(
        'ritual_get_16Q3DCameraPrivate26m_isViewMatrixUpdateActive',
    )

  @m_xRotation.GET
  def _getM_xRotation(self) -> float:
    """
    Reads Qt's data member 'float Q3DCameraPrivate::m_xRotation'.
    """
    #  reads the data member float Q3DCameraPrivate::m_xRotation
    return self.uglySide.call('ritual_get_16Q3DCameraPrivate11m_xRotation')

  @m_yRotation.GET
  def _getM_yRotation(self) -> float:
    """
    Reads Qt's data member 'float Q3DCameraPrivate::m_yRotation'.
    """
    #  reads the data member float Q3DCameraPrivate::m_yRotation
    return self.uglySide.call('ritual_get_16Q3DCameraPrivate11m_yRotation')

  @m_minXRotation.GET
  def _getM_minXRotation(self) -> float:
    """
    Reads Qt's data member 'float Q3DCameraPrivate::m_minXRotation'.
    """
    #  reads the data member float Q3DCameraPrivate::m_minXRotation
    return self.uglySide.call(
        'ritual_get_16Q3DCameraPrivate14m_minXRotation',
    )

  @m_minYRotation.GET
  def _getM_minYRotation(self) -> float:
    """
    Reads Qt's data member 'float Q3DCameraPrivate::m_minYRotation'.
    """
    #  reads the data member float Q3DCameraPrivate::m_minYRotation
    return self.uglySide.call(
        'ritual_get_16Q3DCameraPrivate14m_minYRotation',
    )

  @m_maxXRotation.GET
  def _getM_maxXRotation(self) -> float:
    """
    Reads Qt's data member 'float Q3DCameraPrivate::m_maxXRotation'.
    """
    #  reads the data member float Q3DCameraPrivate::m_maxXRotation
    return self.uglySide.call(
        'ritual_get_16Q3DCameraPrivate14m_maxXRotation',
    )

  @m_maxYRotation.GET
  def _getM_maxYRotation(self) -> float:
    """
    Reads Qt's data member 'float Q3DCameraPrivate::m_maxYRotation'.
    """
    #  reads the data member float Q3DCameraPrivate::m_maxYRotation
    return self.uglySide.call(
        'ritual_get_16Q3DCameraPrivate14m_maxYRotation',
    )

  @m_zoomLevel.GET
  def _getM_zoomLevel(self) -> float:
    """
    Reads Qt's data member 'float Q3DCameraPrivate::m_zoomLevel'.
    """
    #  reads the data member float Q3DCameraPrivate::m_zoomLevel
    return self.uglySide.call('ritual_get_16Q3DCameraPrivate11m_zoomLevel')

  @m_minZoomLevel.GET
  def _getM_minZoomLevel(self) -> float:
    """
    Reads Qt's data member 'float Q3DCameraPrivate::m_minZoomLevel'.
    """
    #  reads the data member float Q3DCameraPrivate::m_minZoomLevel
    return self.uglySide.call(
        'ritual_get_16Q3DCameraPrivate14m_minZoomLevel',
    )

  @m_maxZoomLevel.GET
  def _getM_maxZoomLevel(self) -> float:
    """
    Reads Qt's data member 'float Q3DCameraPrivate::m_maxZoomLevel'.
    """
    #  reads the data member float Q3DCameraPrivate::m_maxZoomLevel
    return self.uglySide.call(
        'ritual_get_16Q3DCameraPrivate14m_maxZoomLevel',
    )

  @m_wrapXRotation.GET
  def _getM_wrapXRotation(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DCameraPrivate::m_wrapXRotation'.
    """
    #  reads the data member bool Q3DCameraPrivate::m_wrapXRotation
    return self.uglySide.call(
        'ritual_get_16Q3DCameraPrivate15m_wrapXRotation',
    )

  @m_wrapYRotation.GET
  def _getM_wrapYRotation(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DCameraPrivate::m_wrapYRotation'.
    """
    #  reads the data member bool Q3DCameraPrivate::m_wrapYRotation
    return self.uglySide.call(
        'ritual_get_16Q3DCameraPrivate15m_wrapYRotation',
    )

  @m_activePreset.GET
  def _getM_activePreset(self) -> Q3DCamera.CameraPreset:
    """
    Reads Qt's data member 'Q3DCamera::CameraPreset
    Q3DCameraPrivate::m_activePreset'.
    """
    #  reads the data member Q3DCamera::CameraPreset
    #      Q3DCameraPrivate::m_activePreset
    return Q3DCamera.CameraPreset(self.uglySide.call(
        'ritual_get_16Q3DCameraPrivate14m_activePreset',
    ))

  @m_requestedTarget.GET
  def _getM_requestedTarget(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Q3DCameraPrivate::m_requestedTarget' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Q3DCameraPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D Q3DCameraPrivate::m_requestedTarget
    address = self.uglySide.call(
        'ritual_get_16Q3DCameraPrivate17m_requestedTarget',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Q3DCameraPrivate::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/q3dcameraprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Q3DCameraPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16Q3DCameraPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def minXRotation(self) -> float:
    """
    Calls Qt's 'float Q3DCameraPrivate::minXRotation() const'.

    Qt's own words: https://doc.qt.io/qt-6/q3dcameraprivate.html#minXRotation
    """
    #  float Q3DCameraPrivate::minXRotation() const
    return self.uglySide.call('ritual_ZNK16Q3DCameraPrivate12minXRotationEv')

  def minYRotation(self) -> float:
    """
    Calls Qt's 'float Q3DCameraPrivate::minYRotation() const'.

    Qt's own words: https://doc.qt.io/qt-6/q3dcameraprivate.html#minYRotation
    """
    #  float Q3DCameraPrivate::minYRotation() const
    return self.uglySide.call('ritual_ZNK16Q3DCameraPrivate12minYRotationEv')

  def maxXRotation(self) -> float:
    """
    Calls Qt's 'float Q3DCameraPrivate::maxXRotation() const'.

    Qt's own words: https://doc.qt.io/qt-6/q3dcameraprivate.html#maxXRotation
    """
    #  float Q3DCameraPrivate::maxXRotation() const
    return self.uglySide.call('ritual_ZNK16Q3DCameraPrivate12maxXRotationEv')

  def maxYRotation(self) -> float:
    """
    Calls Qt's 'float Q3DCameraPrivate::maxYRotation() const'.

    Qt's own words: https://doc.qt.io/qt-6/q3dcameraprivate.html#maxYRotation
    """
    #  float Q3DCameraPrivate::maxYRotation() const
    return self.uglySide.call('ritual_ZNK16Q3DCameraPrivate12maxYRotationEv')

  def viewMatrix(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 Q3DCameraPrivate::viewMatrix() const'.

    Qt's own words: https://doc.qt.io/qt-6/q3dcameraprivate.html#viewMatrix

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 Q3DCameraPrivate::viewMatrix() const
    address = self.uglySide.call(
        'ritual_ZNK16Q3DCameraPrivate10viewMatrixEv',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  def isViewMatrixAutoUpdateEnabled(self) -> bool:
    """
    Calls Qt's 'bool Q3DCameraPrivate::isViewMatrixAutoUpdateEnabled()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dcameraprivate.html
    """
    #  bool Q3DCameraPrivate::isViewMatrixAutoUpdateEnabled() const
    return self.uglySide.call(
        'ritual_ZNK16Q3DCameraPrivate29isViewMatrixAutoUpdateEnabledEv',
    )

  @overload(QVector3D, float, float)
  def calculatePositionRelativeToCamera(
      self,
      relativePosition: QVector3D,
      fixedRotation: float,
      distanceModifier: float,
  ) -> QVector3D:
    """
    Calls Qt's 'QVector3D
    Q3DCameraPrivate::calculatePositionRelativeToCamera(const QVector3D
    &relativePosition, float fixedRotation, float distanceModifier) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dcameraprivate.html

    Parameters
    ----------

    relativePosition : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    fixedRotation : float
      Passed on as it is.

    distanceModifier : float
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D Q3DCameraPrivate::calculatePositionRelativeToCamera(const
    #      QVector3D &relativePosition, float fixedRotation, float
    #      distanceModifier) const
    address = self.uglySide.call(
        'ritual_ZNK16Q3DCameraPrivate33calculatePositionRelativeToCameraERK'
        '9QVector3Dff',
        self._valueOf(relativePosition), fixedRotation, distanceModifier,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: Q3DCamera) -> None:
    """
    Writes Qt's data member 'Q3DCamera * Q3DCameraPrivate::q_ptr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Q3DCamera, NoneType)):
      raise TypeException('q_ptr', value, Q3DCamera, NoneType)
    #  writes the data member Q3DCamera * Q3DCameraPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate5q_ptr', self._addressOf(value),
    )

  @m_actualTarget.SET
  def _setM_actualTarget(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D Q3DCameraPrivate::m_actualTarget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_actualTarget', value, QVector3D)
    #  writes the data member QVector3D Q3DCameraPrivate::m_actualTarget
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate14m_actualTarget',
        self._valueOf(value),
    )

  @m_up.SET
  def _setM_up(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D Q3DCameraPrivate::m_up'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_up', value, QVector3D)
    #  writes the data member QVector3D Q3DCameraPrivate::m_up
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate4m_up', self._valueOf(value),
    )

  @m_viewMatrix.SET
  def _setM_viewMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4 Q3DCameraPrivate::m_viewMatrix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_viewMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 Q3DCameraPrivate::m_viewMatrix
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate12m_viewMatrix', self._valueOf(value),
    )

  @m_isViewMatrixUpdateActive.SET
  def _setM_isViewMatrixUpdateActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DCameraPrivate::m_isViewMatrixUpdateActive'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isViewMatrixUpdateActive', value, bool)
    #  writes the data member bool
    #      Q3DCameraPrivate::m_isViewMatrixUpdateActive
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate26m_isViewMatrixUpdateActive', value,
    )

  @m_xRotation.SET
  def _setM_xRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float Q3DCameraPrivate::m_xRotation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_xRotation', value, int, float)
    #  writes the data member float Q3DCameraPrivate::m_xRotation
    self.uglySide.call('ritual_set_16Q3DCameraPrivate11m_xRotation', value)

  @m_yRotation.SET
  def _setM_yRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float Q3DCameraPrivate::m_yRotation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_yRotation', value, int, float)
    #  writes the data member float Q3DCameraPrivate::m_yRotation
    self.uglySide.call('ritual_set_16Q3DCameraPrivate11m_yRotation', value)

  @m_minXRotation.SET
  def _setM_minXRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float Q3DCameraPrivate::m_minXRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minXRotation', value, int, float)
    #  writes the data member float Q3DCameraPrivate::m_minXRotation
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate14m_minXRotation', value,
    )

  @m_minYRotation.SET
  def _setM_minYRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float Q3DCameraPrivate::m_minYRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minYRotation', value, int, float)
    #  writes the data member float Q3DCameraPrivate::m_minYRotation
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate14m_minYRotation', value,
    )

  @m_maxXRotation.SET
  def _setM_maxXRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float Q3DCameraPrivate::m_maxXRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxXRotation', value, int, float)
    #  writes the data member float Q3DCameraPrivate::m_maxXRotation
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate14m_maxXRotation', value,
    )

  @m_maxYRotation.SET
  def _setM_maxYRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float Q3DCameraPrivate::m_maxYRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxYRotation', value, int, float)
    #  writes the data member float Q3DCameraPrivate::m_maxYRotation
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate14m_maxYRotation', value,
    )

  @m_zoomLevel.SET
  def _setM_zoomLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'float Q3DCameraPrivate::m_zoomLevel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_zoomLevel', value, int, float)
    #  writes the data member float Q3DCameraPrivate::m_zoomLevel
    self.uglySide.call('ritual_set_16Q3DCameraPrivate11m_zoomLevel', value)

  @m_minZoomLevel.SET
  def _setM_minZoomLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'float Q3DCameraPrivate::m_minZoomLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minZoomLevel', value, int, float)
    #  writes the data member float Q3DCameraPrivate::m_minZoomLevel
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate14m_minZoomLevel', value,
    )

  @m_maxZoomLevel.SET
  def _setM_maxZoomLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'float Q3DCameraPrivate::m_maxZoomLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxZoomLevel', value, int, float)
    #  writes the data member float Q3DCameraPrivate::m_maxZoomLevel
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate14m_maxZoomLevel', value,
    )

  @m_wrapXRotation.SET
  def _setM_wrapXRotation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DCameraPrivate::m_wrapXRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_wrapXRotation', value, bool)
    #  writes the data member bool Q3DCameraPrivate::m_wrapXRotation
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate15m_wrapXRotation', value,
    )

  @m_wrapYRotation.SET
  def _setM_wrapYRotation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DCameraPrivate::m_wrapYRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_wrapYRotation', value, bool)
    #  writes the data member bool Q3DCameraPrivate::m_wrapYRotation
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate15m_wrapYRotation', value,
    )

  @m_activePreset.SET
  def _setM_activePreset(self, value: Q3DCamera.CameraPreset) -> None:
    """
    Writes Qt's data member 'Q3DCamera::CameraPreset
    Q3DCameraPrivate::m_activePreset'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Q3DCamera.CameraPreset):
      raise TypeException('m_activePreset', value, Q3DCamera.CameraPreset)
    #  writes the data member Q3DCamera::CameraPreset
    #      Q3DCameraPrivate::m_activePreset
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate14m_activePreset', value.value,
    )

  @m_requestedTarget.SET
  def _setM_requestedTarget(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D Q3DCameraPrivate::m_requestedTarget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_requestedTarget', value, QVector3D)
    #  writes the data member QVector3D Q3DCameraPrivate::m_requestedTarget
    self.uglySide.call(
        'ritual_set_16Q3DCameraPrivate17m_requestedTarget',
        self._valueOf(value),
    )

  @overload(float)
  def setXRotation(self, rotation: float) -> None:
    """
    Calls Qt's 'void Q3DCameraPrivate::setXRotation(float rotation)'.

    Qt's own words: https://doc.qt.io/qt-6/q3dcameraprivate.html#setXRotation

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void Q3DCameraPrivate::setXRotation(float rotation)
    self.uglySide.call(
        'ritual_ZN16Q3DCameraPrivate12setXRotationEf', rotation,
    )

  @overload(float)
  def setYRotation(self, rotation: float) -> None:
    """
    Calls Qt's 'void Q3DCameraPrivate::setYRotation(float rotation)'.

    Qt's own words: https://doc.qt.io/qt-6/q3dcameraprivate.html#setYRotation

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void Q3DCameraPrivate::setYRotation(float rotation)
    self.uglySide.call(
        'ritual_ZN16Q3DCameraPrivate12setYRotationEf', rotation,
    )

  @overload(QVector3D, QVector3D, QVector3D)
  def setBaseOrientation(
      self,
      defaultPosition: QVector3D,
      defaultTarget: QVector3D,
      defaultUp: QVector3D,
  ) -> None:
    """
    Calls Qt's 'void Q3DCameraPrivate::setBaseOrientation(const QVector3D
    &defaultPosition, const QVector3D &defaultTarget, const QVector3D
    &defaultUp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dcameraprivate.html#setBaseOrientation

    Parameters
    ----------

    defaultPosition : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    defaultTarget : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    defaultUp : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void Q3DCameraPrivate::setBaseOrientation(const QVector3D
    #      &defaultPosition, const QVector3D &defaultTarget, const QVector3D
    #      &defaultUp)
    self.uglySide.call(
        'ritual_ZN16Q3DCameraPrivate18setBaseOrientationERK9QVector3DS2_S2_',
        self._valueOf(defaultPosition), self._valueOf(defaultTarget),
        self._valueOf(defaultUp),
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
    Qt's 'Q3DCameraPrivate::Q3DCameraPrivate(Q3DCamera *q)': leans on
    'Q3DCameraPrivate::qt_metacall(QMetaObject::Call, int, void**)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'Q3DCameraPrivate.__init__' has no cute function yet. Qt's "
        "'Q3DCameraPrivate::Q3DCameraPrivate(Q3DCamera *q)': leans on "
        "'Q3DCameraPrivate::qt_metacall(QMetaObject::Call, int, void**)', "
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

  @overload(Q3DCamera)
  def sync(self, other: Q3DCamera) -> None:
    """
    Calls Qt's 'void Q3DCameraPrivate::sync(Q3DCamera &other)'.

    Qt's own words: https://doc.qt.io/qt-6/q3dcameraprivate.html#sync

    Parameters
    ----------

    other : Q3DCamera
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void Q3DCameraPrivate::sync(Q3DCamera &other)
    self.uglySide.call(
        'ritual_ZN16Q3DCameraPrivate4syncER9Q3DCamera',
        self._addressOf(other),
    )

  @overload(float)
  def minXRotationChanged(self, rotation: float) -> None:
    """
    Calls Qt's 'void Q3DCameraPrivate::minXRotationChanged(float rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dcameraprivate.html#minXRotationChanged

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void Q3DCameraPrivate::minXRotationChanged(float rotation)
    self.uglySide.call(
        'ritual_ZN16Q3DCameraPrivate19minXRotationChangedEf', rotation,
    )

  @overload(float)
  def minYRotationChanged(self, rotation: float) -> None:
    """
    Calls Qt's 'void Q3DCameraPrivate::minYRotationChanged(float rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dcameraprivate.html#minYRotationChanged

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void Q3DCameraPrivate::minYRotationChanged(float rotation)
    self.uglySide.call(
        'ritual_ZN16Q3DCameraPrivate19minYRotationChangedEf', rotation,
    )

  @overload(float)
  def maxXRotationChanged(self, rotation: float) -> None:
    """
    Calls Qt's 'void Q3DCameraPrivate::maxXRotationChanged(float rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dcameraprivate.html#maxXRotationChanged

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void Q3DCameraPrivate::maxXRotationChanged(float rotation)
    self.uglySide.call(
        'ritual_ZN16Q3DCameraPrivate19maxXRotationChangedEf', rotation,
    )

  @overload(float)
  def maxYRotationChanged(self, rotation: float) -> None:
    """
    Calls Qt's 'void Q3DCameraPrivate::maxYRotationChanged(float rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dcameraprivate.html#maxYRotationChanged

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void Q3DCameraPrivate::maxYRotationChanged(float rotation)
    self.uglySide.call(
        'ritual_ZN16Q3DCameraPrivate19maxYRotationChangedEf', rotation,
    )

  @overload(QMatrix4x4)
  def viewMatrixChanged(self, viewMatrix: QMatrix4x4) -> None:
    """
    Calls Qt's 'void Q3DCameraPrivate::viewMatrixChanged(const QMatrix4x4
    &viewMatrix)'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dcameraprivate.html#viewMatrixChanged

    Parameters
    ----------

    viewMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void Q3DCameraPrivate::viewMatrixChanged(const QMatrix4x4 &viewMatrix)
    self.uglySide.call(
        'ritual_ZN16Q3DCameraPrivate17viewMatrixChangedERK10QMatrix4x4',
        self._valueOf(viewMatrix),
    )

  @overload(bool)
  def viewMatrixAutoUpdateChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void Q3DCameraPrivate::viewMatrixAutoUpdateChanged(bool
    enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dcameraprivate.html#viewMatrixAutoUpdateChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void Q3DCameraPrivate::viewMatrixAutoUpdateChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN16Q3DCameraPrivate27viewMatrixAutoUpdateChangedEb',
        enabled,
    )

  @staticmethod
  def setMaxXRotation(*__, **_) -> Never:
    """
    Qt's 'void Q3DCameraPrivate::setMaxXRotation(float rotation)': leans on
    'Q3DCameraPrivate::maxXRotationChanged(float)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Q3DCameraPrivate.setMaxXRotation' has no cute function yet. Qt's "
        "'void Q3DCameraPrivate::setMaxXRotation(float rotation)': leans on "
        "'Q3DCameraPrivate::maxXRotationChanged(float)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setMaxYRotation(*__, **_) -> Never:
    """
    Qt's 'void Q3DCameraPrivate::setMaxYRotation(float rotation)': leans on
    'Q3DCameraPrivate::maxYRotationChanged(float)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Q3DCameraPrivate.setMaxYRotation' has no cute function yet. Qt's "
        "'void Q3DCameraPrivate::setMaxYRotation(float rotation)': leans on "
        "'Q3DCameraPrivate::maxYRotationChanged(float)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setMinXRotation(*__, **_) -> Never:
    """
    Qt's 'void Q3DCameraPrivate::setMinXRotation(float rotation)': leans on
    'Q3DCameraPrivate::minXRotationChanged(float)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Q3DCameraPrivate.setMinXRotation' has no cute function yet. Qt's "
        "'void Q3DCameraPrivate::setMinXRotation(float rotation)': leans on "
        "'Q3DCameraPrivate::minXRotationChanged(float)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setMinYRotation(*__, **_) -> Never:
    """
    Qt's 'void Q3DCameraPrivate::setMinYRotation(float rotation)': leans on
    'Q3DCameraPrivate::minYRotationChanged(float)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Q3DCameraPrivate.setMinYRotation' has no cute function yet. Qt's "
        "'void Q3DCameraPrivate::setMinYRotation(float rotation)': leans on "
        "'Q3DCameraPrivate::minYRotationChanged(float)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setViewMatrix(*__, **_) -> Never:
    """
    Qt's 'void Q3DCameraPrivate::setViewMatrix(const QMatrix4x4
    &viewMatrix)': leans on 'Q3DCameraPrivate::viewMatrixChanged(QMatrix4x4
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'Q3DCameraPrivate.setViewMatrix' has no cute function yet. Qt's "
        "'void Q3DCameraPrivate::setViewMatrix(const QMatrix4x4 "
        "&viewMatrix)': leans on "
        "'Q3DCameraPrivate::viewMatrixChanged(QMatrix4x4 const&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setViewMatrixAutoUpdateEnabled(*__, **_) -> Never:
    """
    Qt's 'void Q3DCameraPrivate::setViewMatrixAutoUpdateEnabled(bool
    isEnabled)': leans on
    'Q3DCameraPrivate::viewMatrixAutoUpdateChanged(bool)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'Q3DCameraPrivate.setViewMatrixAutoUpdateEnabled' has no cute "
        "function yet. Qt's 'void "
        "Q3DCameraPrivate::setViewMatrixAutoUpdateEnabled(bool isEnabled)': "
        "leans on 'Q3DCameraPrivate::viewMatrixAutoUpdateChanged(bool)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def updateViewMatrix(*__, **_) -> Never:
    """
    Qt's 'void Q3DCameraPrivate::updateViewMatrix(float zoomAdjustment)':
    leans on 'Q3DCameraPrivate::viewMatrixChanged(QMatrix4x4 const&)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'Q3DCameraPrivate.updateViewMatrix' has no cute function yet. Qt's "
        "'void Q3DCameraPrivate::updateViewMatrix(float zoomAdjustment)': "
        "leans on 'Q3DCameraPrivate::viewMatrixChanged(QMatrix4x4 const&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")
