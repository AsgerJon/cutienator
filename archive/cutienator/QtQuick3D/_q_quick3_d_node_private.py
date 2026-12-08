"""
QQuick3DNodePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dnode_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuick3DNodePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
from . import QQuick3DContentLayer, QQuick3DObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaMethod
  from ..QtGui import QMatrix4x4
  from . import QQuick3DNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QMetaMethod = WAIT['QMetaMethod']
  QQuick3DNode = WAIT['QQuick3DNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DNodePrivate(QQuick3DObjectPrivate):
  """
  The cute side of Qt's QQuick3DNodePrivate: a plain Python object standing
  in front of one C++ QQuick3DNodePrivate.

  It is built on the cute 'QQuick3DObjectPrivate', as Qt's
  QQuick3DNodePrivate is built on Qt's QQuick3DObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DNodePrivate that has a ritual and that
  Python can call so far, 12 names in all: 'q_func', 'init',
  'calculateGlobalVariables', 'markSceneTransformDirty',
  'localRotationMatrix', 'sceneRotationMatrix',
  'emitChangesToSceneTransform', 'isSceneTransformRelatedSignal',
  'isDirectionRelatedSignal', 'setIsHiddenInEditor', 'get',
  'setLocalTransform'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQuick3DNodePrivate that Python can read are
  attributes, 16 in all: 'm_rotation', 'm_position', 'm_scale', 'm_pivot',
  'm_tag', 'm_opacity', 'm_staticFlags', 'm_visible', 'm_sceneTransform',
  'm_localTransform', 'm_sceneTransformDirty',
  'm_sceneTransformConnectionCount', 'm_directionConnectionCount',
  'm_isHiddenInEditor', 'm_hasInheritedUniformScale',
  'm_hasExplicitLocalTransform'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuick3DNode *QQuick3DNodePrivate::q_func() const': takes in
    Python what 'QQuick3DNode *QQuick3DNodePrivate::q_func()' takes.
  - Qt's 'QQuick3DNodePrivate::~QQuick3DNodePrivate()': the destructor:
    Python never removes a C++ QQuick3DNodePrivate.

  What to expect
  --------------

  - The C++ QQuick3DNodePrivate is created at the first use, not by
    'QQuick3DNodePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DNodePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuick3DNode)
  @overload(NoneType)
  def get(node: Optional[QQuick3DNode]) -> Optional[QQuick3DNodePrivate]:
    """
    Calls Qt's 'QQuick3DNodePrivate *QQuick3DNodePrivate::get(QQuick3DNode
    *node)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dnodeprivate.html#get

    Parameters
    ----------

    node : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuick3DNodePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNodePrivate *QQuick3DNodePrivate::get(QQuick3DNode *node)
    address = Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN19QQuick3DNodePrivate3getEP12QQuick3DNode',
        CuteMixin._addressOf(node),
    )
    return QQuick3DNodePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DNodePrivate'

  #  A C++ QQuick3DNodePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DNodePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DNodePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_rotation = Field()
  m_position = Field()
  m_scale = Field()
  m_pivot = Field()
  m_tag = Field()
  m_opacity = Field()
  m_staticFlags = Field()
  m_visible = Field()
  m_sceneTransform = Field()
  m_localTransform = Field()
  m_sceneTransformDirty = Field()
  m_sceneTransformConnectionCount = Field()
  m_directionConnectionCount = Field()
  m_isHiddenInEditor = Field()
  m_hasInheritedUniformScale = Field()
  m_hasExplicitLocalTransform = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rotation.GET
  def _getM_rotation(self) -> RotationData:
    """
    Reads Qt's data member 'RotationData QQuick3DNodePrivate::m_rotation' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DNodePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member RotationData QQuick3DNodePrivate::m_rotation
    address = self.uglySide.call(
        'ritual_get_19QQuick3DNodePrivate10m_rotation',
    )
    from ..QtQuick3DUtils import RotationData
    return RotationData._cuteInside(address, self)

  @m_position.GET
  def _getM_position(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DNodePrivate::m_position' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DNodePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QQuick3DNodePrivate::m_position
    address = self.uglySide.call(
        'ritual_get_19QQuick3DNodePrivate10m_position',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_scale.GET
  def _getM_scale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DNodePrivate::m_scale' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuick3DNodePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D QQuick3DNodePrivate::m_scale
    address = self.uglySide.call('ritual_get_19QQuick3DNodePrivate7m_scale')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_pivot.GET
  def _getM_pivot(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DNodePrivate::m_pivot' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuick3DNodePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D QQuick3DNodePrivate::m_pivot
    address = self.uglySide.call('ritual_get_19QQuick3DNodePrivate7m_pivot')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_tag.GET
  def _getM_tag(self) -> QSSGRenderFlag:
    """
    Reads Qt's data member 'QSSGRenderNodeTag QQuick3DNodePrivate::m_tag' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DNodePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGRenderNodeTag QQuick3DNodePrivate::m_tag
    address = self.uglySide.call('ritual_get_19QQuick3DNodePrivate5m_tag')
    from ..QtQuick3DUtils import QSSGRenderFlag
    return QSSGRenderFlag._cuteInside(address, self)

  @m_opacity.GET
  def _getM_opacity(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DNodePrivate::m_opacity'.
    """
    #  reads the data member float QQuick3DNodePrivate::m_opacity
    return self.uglySide.call('ritual_get_19QQuick3DNodePrivate9m_opacity')

  @m_staticFlags.GET
  def _getM_staticFlags(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DNodePrivate::m_staticFlags'.
    """
    #  reads the data member int QQuick3DNodePrivate::m_staticFlags
    return self.uglySide.call(
        'ritual_get_19QQuick3DNodePrivate13m_staticFlags',
    )

  @m_visible.GET
  def _getM_visible(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DNodePrivate::m_visible'.
    """
    #  reads the data member bool QQuick3DNodePrivate::m_visible
    return self.uglySide.call('ritual_get_19QQuick3DNodePrivate9m_visible')

  @m_sceneTransform.GET
  def _getM_sceneTransform(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QQuick3DNodePrivate::m_sceneTransform'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DNodePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMatrix4x4 QQuick3DNodePrivate::m_sceneTransform
    address = self.uglySide.call(
        'ritual_get_19QQuick3DNodePrivate16m_sceneTransform',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_localTransform.GET
  def _getM_localTransform(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QQuick3DNodePrivate::m_localTransform'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DNodePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMatrix4x4 QQuick3DNodePrivate::m_localTransform
    address = self.uglySide.call(
        'ritual_get_19QQuick3DNodePrivate16m_localTransform',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_sceneTransformDirty.GET
  def _getM_sceneTransformDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DNodePrivate::m_sceneTransformDirty'.
    """
    #  reads the data member bool QQuick3DNodePrivate::m_sceneTransformDirty
    return self.uglySide.call(
        'ritual_get_19QQuick3DNodePrivate21m_sceneTransformDirty',
    )

  @m_sceneTransformConnectionCount.GET
  def _getM_sceneTransformConnectionCount(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DNodePrivate::m_sceneTransformConnectionCount'.
    """
    #  reads the data member int
    #      QQuick3DNodePrivate::m_sceneTransformConnectionCount
    return self.uglySide.call(
        'ritual_get_19QQuick3DNodePrivate31m_sceneTransformConnectionCount',
    )

  @m_directionConnectionCount.GET
  def _getM_directionConnectionCount(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DNodePrivate::m_directionConnectionCount'.
    """
    #  reads the data member int
    #      QQuick3DNodePrivate::m_directionConnectionCount
    return self.uglySide.call(
        'ritual_get_19QQuick3DNodePrivate26m_directionConnectionCount',
    )

  @m_isHiddenInEditor.GET
  def _getM_isHiddenInEditor(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DNodePrivate::m_isHiddenInEditor'.
    """
    #  reads the data member bool QQuick3DNodePrivate::m_isHiddenInEditor
    return self.uglySide.call(
        'ritual_get_19QQuick3DNodePrivate18m_isHiddenInEditor',
    )

  @m_hasInheritedUniformScale.GET
  def _getM_hasInheritedUniformScale(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DNodePrivate::m_hasInheritedUniformScale'.
    """
    #  reads the data member bool
    #      QQuick3DNodePrivate::m_hasInheritedUniformScale
    return self.uglySide.call(
        'ritual_get_19QQuick3DNodePrivate26m_hasInheritedUniformScale',
    )

  @m_hasExplicitLocalTransform.GET
  def _getM_hasExplicitLocalTransform(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DNodePrivate::m_hasExplicitLocalTransform'.
    """
    #  reads the data member bool
    #      QQuick3DNodePrivate::m_hasExplicitLocalTransform
    return self.uglySide.call(
        'ritual_get_19QQuick3DNodePrivate27m_hasExplicitLocalTransform',
    )

  def localRotationMatrix(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QQuick3DNodePrivate::localRotationMatrix() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dnodeprivate.html#localRotationMatrix

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QQuick3DNodePrivate::localRotationMatrix() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuick3DNodePrivate19localRotationMatrixEv',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  def sceneRotationMatrix(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QQuick3DNodePrivate::sceneRotationMatrix() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dnodeprivate.html#sceneRotationMatrix

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QQuick3DNodePrivate::sceneRotationMatrix() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuick3DNodePrivate19sceneRotationMatrixEv',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @overload(QMetaMethod)
  def isSceneTransformRelatedSignal(self, signal: QMetaMethod) -> bool:
    """
    Calls Qt's 'bool QQuick3DNodePrivate::isSceneTransformRelatedSignal(const
    QMetaMethod &signal) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dnodeprivate.html

    Parameters
    ----------

    signal : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  bool QQuick3DNodePrivate::isSceneTransformRelatedSignal(const
    #      QMetaMethod &signal) const
    return self.uglySide.call(
        'ritual_ZNK19QQuick3DNodePrivate29isSceneTransformRelatedSignalERK1'
        '1QMetaMethod',
        self._valueOf(signal),
    )

  @overload(QMetaMethod)
  def isDirectionRelatedSignal(self, signal: QMetaMethod) -> bool:
    """
    Calls Qt's 'bool QQuick3DNodePrivate::isDirectionRelatedSignal(const
    QMetaMethod &signal) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dnodeprivate.html#isDirectionRelatedSignal

    Parameters
    ----------

    signal : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  bool QQuick3DNodePrivate::isDirectionRelatedSignal(const QMetaMethod
    #      &signal) const
    return self.uglySide.call(
        'ritual_ZNK19QQuick3DNodePrivate24isDirectionRelatedSignalERK11QMet'
        'aMethod',
        self._valueOf(signal),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rotation.SET
  def _setM_rotation(self, value: RotationData) -> None:
    """
    Writes Qt's data member 'RotationData QQuick3DNodePrivate::m_rotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import RotationData
    if not isinstance(value, RotationData):
      raise TypeException('m_rotation', value, RotationData)
    #  writes the data member RotationData QQuick3DNodePrivate::m_rotation
    self.uglySide.call(
        'ritual_set_19QQuick3DNodePrivate10m_rotation', self._valueOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DNodePrivate::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_position', value, QVector3D)
    #  writes the data member QVector3D QQuick3DNodePrivate::m_position
    self.uglySide.call(
        'ritual_set_19QQuick3DNodePrivate10m_position', self._valueOf(value),
    )

  @m_scale.SET
  def _setM_scale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DNodePrivate::m_scale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_scale', value, QVector3D)
    #  writes the data member QVector3D QQuick3DNodePrivate::m_scale
    self.uglySide.call(
        'ritual_set_19QQuick3DNodePrivate7m_scale', self._valueOf(value),
    )

  @m_pivot.SET
  def _setM_pivot(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DNodePrivate::m_pivot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_pivot', value, QVector3D)
    #  writes the data member QVector3D QQuick3DNodePrivate::m_pivot
    self.uglySide.call(
        'ritual_set_19QQuick3DNodePrivate7m_pivot', self._valueOf(value),
    )

  @m_tag.SET
  def _setM_tag(self, value: QSSGRenderFlag) -> None:
    """
    Writes Qt's data member 'QSSGRenderNodeTag QQuick3DNodePrivate::m_tag'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGRenderFlag
    if not isinstance(value, QSSGRenderFlag):
      raise TypeException('m_tag', value, QSSGRenderFlag)
    #  writes the data member QSSGRenderNodeTag QQuick3DNodePrivate::m_tag
    self.uglySide.call(
        'ritual_set_19QQuick3DNodePrivate5m_tag', self._valueOf(value),
    )

  @m_opacity.SET
  def _setM_opacity(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DNodePrivate::m_opacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_opacity', value, int, float)
    #  writes the data member float QQuick3DNodePrivate::m_opacity
    self.uglySide.call('ritual_set_19QQuick3DNodePrivate9m_opacity', value)

  @m_staticFlags.SET
  def _setM_staticFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DNodePrivate::m_staticFlags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_staticFlags', value, int)
    #  writes the data member int QQuick3DNodePrivate::m_staticFlags
    self.uglySide.call(
        'ritual_set_19QQuick3DNodePrivate13m_staticFlags', value,
    )

  @m_visible.SET
  def _setM_visible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DNodePrivate::m_visible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visible', value, bool)
    #  writes the data member bool QQuick3DNodePrivate::m_visible
    self.uglySide.call('ritual_set_19QQuick3DNodePrivate9m_visible', value)

  @m_sceneTransform.SET
  def _setM_sceneTransform(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    QQuick3DNodePrivate::m_sceneTransform'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_sceneTransform', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      QQuick3DNodePrivate::m_sceneTransform
    self.uglySide.call(
        'ritual_set_19QQuick3DNodePrivate16m_sceneTransform',
        self._valueOf(value),
    )

  @m_localTransform.SET
  def _setM_localTransform(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    QQuick3DNodePrivate::m_localTransform'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_localTransform', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      QQuick3DNodePrivate::m_localTransform
    self.uglySide.call(
        'ritual_set_19QQuick3DNodePrivate16m_localTransform',
        self._valueOf(value),
    )

  @m_sceneTransformDirty.SET
  def _setM_sceneTransformDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DNodePrivate::m_sceneTransformDirty'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_sceneTransformDirty', value, bool)
    #  writes the data member bool QQuick3DNodePrivate::m_sceneTransformDirty
    self.uglySide.call(
        'ritual_set_19QQuick3DNodePrivate21m_sceneTransformDirty', value,
    )

  @m_sceneTransformConnectionCount.SET
  def _setM_sceneTransformConnectionCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DNodePrivate::m_sceneTransformConnectionCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sceneTransformConnectionCount', value, int)
    #  writes the data member int
    #      QQuick3DNodePrivate::m_sceneTransformConnectionCount
    self.uglySide.call(
        'ritual_set_19QQuick3DNodePrivate31m_sceneTransformConnectionCount',
        value,
    )

  @m_directionConnectionCount.SET
  def _setM_directionConnectionCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DNodePrivate::m_directionConnectionCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_directionConnectionCount', value, int)
    #  writes the data member int
    #      QQuick3DNodePrivate::m_directionConnectionCount
    self.uglySide.call(
        'ritual_set_19QQuick3DNodePrivate26m_directionConnectionCount',
        value,
    )

  @m_isHiddenInEditor.SET
  def _setM_isHiddenInEditor(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DNodePrivate::m_isHiddenInEditor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isHiddenInEditor', value, bool)
    #  writes the data member bool QQuick3DNodePrivate::m_isHiddenInEditor
    self.uglySide.call(
        'ritual_set_19QQuick3DNodePrivate18m_isHiddenInEditor', value,
    )

  @m_hasInheritedUniformScale.SET
  def _setM_hasInheritedUniformScale(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DNodePrivate::m_hasInheritedUniformScale'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasInheritedUniformScale', value, bool)
    #  writes the data member bool
    #      QQuick3DNodePrivate::m_hasInheritedUniformScale
    self.uglySide.call(
        'ritual_set_19QQuick3DNodePrivate26m_hasInheritedUniformScale',
        value,
    )

  @m_hasExplicitLocalTransform.SET
  def _setM_hasExplicitLocalTransform(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DNodePrivate::m_hasExplicitLocalTransform'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasExplicitLocalTransform', value, bool)
    #  writes the data member bool
    #      QQuick3DNodePrivate::m_hasExplicitLocalTransform
    self.uglySide.call(
        'ritual_set_19QQuick3DNodePrivate27m_hasExplicitLocalTransform',
        value,
    )

  @overload(bool)
  def setIsHiddenInEditor(self, isHidden: bool) -> None:
    """
    Calls Qt's 'void QQuick3DNodePrivate::setIsHiddenInEditor(bool
    isHidden)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dnodeprivate.html#setIsHiddenInEditor

    Parameters
    ----------

    isHidden : bool
      Passed on as it is.
    """
    #  void QQuick3DNodePrivate::setIsHiddenInEditor(bool isHidden)
    self.uglySide.call(
        'ritual_ZN19QQuick3DNodePrivate19setIsHiddenInEditorEb', isHidden,
    )

  @overload(QMatrix4x4)
  def setLocalTransform(self, transform: QMatrix4x4) -> None:
    """
    Calls Qt's 'void QQuick3DNodePrivate::setLocalTransform(const QMatrix4x4
    &transform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dnodeprivate.html#setLocalTransform

    Parameters
    ----------

    transform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void QQuick3DNodePrivate::setLocalTransform(const QMatrix4x4
    #      &transform)
    self.uglySide.call(
        'ritual_ZN19QQuick3DNodePrivate17setLocalTransformERK10QMatrix4x4',
        self._valueOf(transform),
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

  @overload(QSSGRenderGraphObject.Type)
  @overload(QSSGRenderGraphObject.Type, QQuick3DContentLayer.LayerFlag)
  def __init__(
      self,
      t: QSSGRenderGraphObject.Type,
      layerFlag: QQuick3DContentLayer.LayerFlag = (
          QQuick3DContentLayer.LayerFlag.Layer0),
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DNodePrivate::QQuick3DNodePrivate(QQuick3DObjectPrivate::Type t,
    QQuick3DContentLayer::LayerFlag layerFlag)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dnodeprivate.html#QQuick3DNodePrivate

    Parameters
    ----------

    t : QSSGRenderGraphObject.Type
      Passed on as its number.

    layerFlag : QQuick3DContentLayer.LayerFlag
      Passed on as its number. May be left out, as in Qt: it is then
      QQuick3DContentLayer.LayerFlag.Layer0.
    """
    #  QQuick3DNodePrivate::QQuick3DNodePrivate(QQuick3DObjectPrivate::Type
    #      t, QQuick3DContentLayer::LayerFlag layerFlag)
    self._noteCreation(QQuick3DNodePrivate, lambda: Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN19QQuick3DNodePrivateC1EN21QSSGRenderGraphObject4TypeEN20'
        'QQuick3DContentLayer9LayerFlagE',
        t.value, layerFlag.value,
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

  def q_func(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuick3DNodePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dnodeprivate.html#q_func

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuick3DNodePrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QQuick3DNodePrivate6q_funcEv')
    from . import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQuick3DNodePrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dnodeprivate.html#init
    """
    #  void QQuick3DNodePrivate::init()
    self.uglySide.call('ritual_ZN19QQuick3DNodePrivate4initEv')

  def calculateGlobalVariables(self) -> None:
    """
    Calls Qt's 'void QQuick3DNodePrivate::calculateGlobalVariables()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dnodeprivate.html#calculateGlobalVariables
    """
    #  void QQuick3DNodePrivate::calculateGlobalVariables()
    self.uglySide.call(
        'ritual_ZN19QQuick3DNodePrivate24calculateGlobalVariablesEv',
    )

  def markSceneTransformDirty(self) -> None:
    """
    Calls Qt's 'void QQuick3DNodePrivate::markSceneTransformDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dnodeprivate.html#markSceneTransformDirty
    """
    #  void QQuick3DNodePrivate::markSceneTransformDirty()
    self.uglySide.call(
        'ritual_ZN19QQuick3DNodePrivate23markSceneTransformDirtyEv',
    )

  def emitChangesToSceneTransform(self) -> None:
    """
    Calls Qt's 'void QQuick3DNodePrivate::emitChangesToSceneTransform()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dnodeprivate.html
    """
    #  void QQuick3DNodePrivate::emitChangesToSceneTransform()
    self.uglySide.call(
        'ritual_ZN19QQuick3DNodePrivate27emitChangesToSceneTransformEv',
    )
