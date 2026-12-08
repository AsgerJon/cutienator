"""
QQuick3DParticleSceneShape binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlesceneshape_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleSceneShape to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMetaObject, QObject
from . import QQuick3DParticleAbstractShape

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QVector3D
  from ..QtQuick3D import QQuick3DGeometry, QQuick3DModel, QQuick3DNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DModel = WAIT['QQuick3DModel']
  QQuick3DNode = WAIT['QQuick3DNode']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DParticleSceneShape(QQuick3DParticleAbstractShape):
  """
  The cute side of Qt's QQuick3DParticleSceneShape: a plain Python object
  standing in front of one C++ QQuick3DParticleSceneShape.

  It is built on the cute 'QQuick3DParticleAbstractShape', as Qt's
  QQuick3DParticleSceneShape is built on Qt's QQuick3DParticleAbstractShape,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DParticleSceneShape that has a ritual and
  that Python can call so far, 30 names in all: 'metaObject', 'tr', 'scene',
  'sceneCenter', 'sceneExtents', 'shapeResolution', 'geometry',
  'excludedNodes', 'setScene', 'setSceneCenter', 'setSceneExtents',
  'setShapeResolution', 'setExcludedNodes', 'getPosition',
  'getSurfaceNormal', 'sceneChanged', 'sceneCenterChanged',
  'sceneExtentsChanged', 'shapeResolutionChanged', 'geometryChanged',
  'excludedNodesChanged', 'randomPositionModel', 'createShapeData',
  'clearModelVertexPositions', 'calculateModelVertexPositions',
  'excludeTriangles', 'updateGeometry', 'isVisibleRecursive', 'isExcluded',
  'markDirty'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QQuick3DParticleSceneShape that Python can read are
  attributes, 10 in all: 'm_excludeList', 'm_geometry', 'm_root', 'm_scene',
  'm_sceneData', 'm_cachedNormal', 'm_sceneCenter', 'm_sceneExtents',
  'm_shapeResolution', 'm_cachedIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DParticleSceneShape::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuick3DParticleSceneShape::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DParticleSceneShape::~QQuick3DParticleSceneShape()': the
    destructor: Python never removes a C++ QQuick3DParticleSceneShape.

  What has no ritual
  ------------------

  2 of the 36 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DParticleSceneShape is created at the first use, not by
    'QQuick3DParticleSceneShape(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DParticleSceneShape.
  - Qt tells when it has removed the C++ QQuick3DParticleSceneShape. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QQuick3DParticleSceneShape, each a class in
  #  here as in C++.

  class ShapeData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DParticleSceneShape::ShapeData: a plain
    Python object standing in front of one C++
    QQuick3DParticleSceneShape::ShapeData.

    C++ hands a QQuick3DParticleSceneShape::ShapeData around as a copy, so
    every C++ QQuick3DParticleSceneShape::ShapeData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQuick3DParticleSceneShape::ShapeData that has a
    ritual and that Python can call so far, 1 name in all: 'clear'. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuick3DParticleSceneShape::ShapeData that Python can read are
    attributes, 12 in all: 'model', 'vertexPositions',
    'modelTriangleAreasSum', 'modelTriangleAreas', 'modelTriangleCenter',
    'dirty', 'hasVertices', 'visible', 'excluded', 'excludedDirty',
    'sceneTransformConnection', 'visibilityConnection'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DParticleSceneShape::ShapeData::~ShapeData()': the
      destructor: Python removes its C++
      QQuick3DParticleSceneShape::ShapeData by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQuick3DParticleSceneShape::ShapeData is created at the first
      use, not by 'QQuick3DParticleSceneShape::ShapeData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DParticleSceneShape::ShapeData back gives a
      copy the ritual made for Python, in a new cute
      QQuick3DParticleSceneShape::ShapeData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DParticleSceneShape::ShapeData'

    #  Qt's '~QQuick3DParticleSceneShape::ShapeData()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QQuick3DParticleSceneShape::ShapeData behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN26QQuick3DParticleSceneShape9ShapeDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DParticleSceneShape::ShapeData, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    model = Field()
    vertexPositions = Field()
    modelTriangleAreasSum = Field()
    modelTriangleAreas = Field()
    modelTriangleCenter = Field()
    dirty = Field()
    hasVertices = Field()
    visible = Field()
    excluded = Field()
    excludedDirty = Field()
    sceneTransformConnection = Field()
    visibilityConnection = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @model.GET
    def _getModel(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuick3DParticleSceneShape::ShapeData::model'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuick3DParticleSceneShape::ShapeData::model
      address = self.uglySide.call(
          'ritual_get_26QQuick3DParticleSceneShape9ShapeData5model',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @vertexPositions.GET
    def _getVertexPositions(self) -> QList[QVector3D]:
      """
      Reads Qt's data member 'QVector<QVector3D>
      QQuick3DParticleSceneShape::ShapeData::vertexPositions' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QQuick3DParticleSceneShape::ShapeData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector<QVector3D>
      #      QQuick3DParticleSceneShape::ShapeData::vertexPositions
      address = self.uglySide.call(
          'ritual_get_26QQuick3DParticleSceneShape9ShapeData15vertexPositio'
          'ns',
      )
      from ..QtGui import QVector3D
      return QList[QVector3D]._cuteInside(address, self)

    @modelTriangleAreasSum.GET
    def _getModelTriangleAreasSum(self) -> float:
      """
      Reads Qt's data member 'float
      QQuick3DParticleSceneShape::ShapeData::modelTriangleAreasSum'.
      """
      #  reads the data member float
      #      QQuick3DParticleSceneShape::ShapeData::modelTriangleAreasSum
      return self.uglySide.call(
          'ritual_get_26QQuick3DParticleSceneShape9ShapeData21modelTriangle'
          'AreasSum',
      )

    @modelTriangleAreas.GET
    def _getModelTriangleAreas(self) -> QList['float']:
      """
      Reads Qt's data member 'QVector<float>
      QQuick3DParticleSceneShape::ShapeData::modelTriangleAreas' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQuick3DParticleSceneShape::ShapeData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector<float>
      #      QQuick3DParticleSceneShape::ShapeData::modelTriangleAreas
      address = self.uglySide.call(
          'ritual_get_26QQuick3DParticleSceneShape9ShapeData18modelTriangle'
          'Areas',
      )
      return QList['float']._cuteInside(address, self)

    @modelTriangleCenter.GET
    def _getModelTriangleCenter(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuick3DParticleSceneShape::ShapeData::modelTriangleCenter' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQuick3DParticleSceneShape::ShapeData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector3D
      #      QQuick3DParticleSceneShape::ShapeData::modelTriangleCenter
      address = self.uglySide.call(
          'ritual_get_26QQuick3DParticleSceneShape9ShapeData19modelTriangle'
          'Center',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @dirty.GET
    def _getDirty(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuick3DParticleSceneShape::ShapeData::dirty'.
      """
      #  reads the data member bool
      #      QQuick3DParticleSceneShape::ShapeData::dirty
      return self.uglySide.call(
          'ritual_get_26QQuick3DParticleSceneShape9ShapeData5dirty',
      )

    @hasVertices.GET
    def _getHasVertices(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuick3DParticleSceneShape::ShapeData::hasVertices'.
      """
      #  reads the data member bool
      #      QQuick3DParticleSceneShape::ShapeData::hasVertices
      return self.uglySide.call(
          'ritual_get_26QQuick3DParticleSceneShape9ShapeData11hasVertices',
      )

    @visible.GET
    def _getVisible(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuick3DParticleSceneShape::ShapeData::visible'.
      """
      #  reads the data member bool
      #      QQuick3DParticleSceneShape::ShapeData::visible
      return self.uglySide.call(
          'ritual_get_26QQuick3DParticleSceneShape9ShapeData7visible',
      )

    @excluded.GET
    def _getExcluded(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuick3DParticleSceneShape::ShapeData::excluded'.
      """
      #  reads the data member bool
      #      QQuick3DParticleSceneShape::ShapeData::excluded
      return self.uglySide.call(
          'ritual_get_26QQuick3DParticleSceneShape9ShapeData8excluded',
      )

    @excludedDirty.GET
    def _getExcludedDirty(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuick3DParticleSceneShape::ShapeData::excludedDirty'.
      """
      #  reads the data member bool
      #      QQuick3DParticleSceneShape::ShapeData::excludedDirty
      return self.uglySide.call(
          'ritual_get_26QQuick3DParticleSceneShape9ShapeData13excludedDirty',
      )

    @sceneTransformConnection.GET
    def _getSceneTransformConnection(self) -> QMetaObject.Connection:
      """
      Reads Qt's data member 'QMetaObject::Connection
      QQuick3DParticleSceneShape::ShapeData::sceneTransformConnection' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QQuick3DParticleSceneShape::ShapeData. It keeps
      this object alive while it is held.
      """
      #  reads the data member QMetaObject::Connection
      #      QQuick3DParticleSceneShape::ShapeData::sceneTransformConnection
      address = self.uglySide.call(
          'ritual_get_26QQuick3DParticleSceneShape9ShapeData24sceneTransfor'
          'mConnection',
      )
      return QMetaObject.Connection._cuteInside(address, self)

    @visibilityConnection.GET
    def _getVisibilityConnection(self) -> QMetaObject.Connection:
      """
      Reads Qt's data member 'QMetaObject::Connection
      QQuick3DParticleSceneShape::ShapeData::visibilityConnection' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQuick3DParticleSceneShape::ShapeData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QMetaObject::Connection
      #      QQuick3DParticleSceneShape::ShapeData::visibilityConnection
      address = self.uglySide.call(
          'ritual_get_26QQuick3DParticleSceneShape9ShapeData20visibilityCon'
          'nection',
      )
      return QMetaObject.Connection._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @model.SET
    def _setModel(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuick3DParticleSceneShape::ShapeData::model'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('model', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuick3DParticleSceneShape::ShapeData::model
      self.uglySide.call(
          'ritual_set_26QQuick3DParticleSceneShape9ShapeData5model',
          self._addressOf(value),
      )

    @vertexPositions.SET
    def _setVertexPositions(self, value: QList[QVector3D]) -> None:
      """
      Writes Qt's data member 'QVector<QVector3D>
      QQuick3DParticleSceneShape::ShapeData::vertexPositions'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if isinstance(value, (list, tuple)):
        value = QList[QVector3D](value)
      if not isinstance(value, QList[QVector3D]):
        raise TypeException('vertexPositions', value, QList[QVector3D])
      #  writes the data member QVector<QVector3D>
      #      QQuick3DParticleSceneShape::ShapeData::vertexPositions
      self.uglySide.call(
          'ritual_set_26QQuick3DParticleSceneShape9ShapeData15vertexPositio'
          'ns',
          self._valueOf(value),
      )

    @modelTriangleAreasSum.SET
    def _setModelTriangleAreasSum(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuick3DParticleSceneShape::ShapeData::modelTriangleAreasSum'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('modelTriangleAreasSum', value, int, float)
      #  writes the data member float
      #      QQuick3DParticleSceneShape::ShapeData::modelTriangleAreasSum
      self.uglySide.call(
          'ritual_set_26QQuick3DParticleSceneShape9ShapeData21modelTriangle'
          'AreasSum',
          value,
      )

    @modelTriangleAreas.SET
    def _setModelTriangleAreas(self, value: QList['float']) -> None:
      """
      Writes Qt's data member 'QVector<float>
      QQuick3DParticleSceneShape::ShapeData::modelTriangleAreas'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList['float'](value)
      if not isinstance(value, QList['float']):
        raise TypeException('modelTriangleAreas', value, QList['float'])
      #  writes the data member QVector<float>
      #      QQuick3DParticleSceneShape::ShapeData::modelTriangleAreas
      self.uglySide.call(
          'ritual_set_26QQuick3DParticleSceneShape9ShapeData18modelTriangle'
          'Areas',
          self._valueOf(value),
      )

    @modelTriangleCenter.SET
    def _setModelTriangleCenter(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuick3DParticleSceneShape::ShapeData::modelTriangleCenter'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('modelTriangleCenter', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuick3DParticleSceneShape::ShapeData::modelTriangleCenter
      self.uglySide.call(
          'ritual_set_26QQuick3DParticleSceneShape9ShapeData19modelTriangle'
          'Center',
          self._valueOf(value),
      )

    @dirty.SET
    def _setDirty(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuick3DParticleSceneShape::ShapeData::dirty'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('dirty', value, bool)
      #  writes the data member bool
      #      QQuick3DParticleSceneShape::ShapeData::dirty
      self.uglySide.call(
          'ritual_set_26QQuick3DParticleSceneShape9ShapeData5dirty', value,
      )

    @hasVertices.SET
    def _setHasVertices(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuick3DParticleSceneShape::ShapeData::hasVertices'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasVertices', value, bool)
      #  writes the data member bool
      #      QQuick3DParticleSceneShape::ShapeData::hasVertices
      self.uglySide.call(
          'ritual_set_26QQuick3DParticleSceneShape9ShapeData11hasVertices',
          value,
      )

    @visible.SET
    def _setVisible(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuick3DParticleSceneShape::ShapeData::visible'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('visible', value, bool)
      #  writes the data member bool
      #      QQuick3DParticleSceneShape::ShapeData::visible
      self.uglySide.call(
          'ritual_set_26QQuick3DParticleSceneShape9ShapeData7visible', value,
      )

    @excluded.SET
    def _setExcluded(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuick3DParticleSceneShape::ShapeData::excluded'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('excluded', value, bool)
      #  writes the data member bool
      #      QQuick3DParticleSceneShape::ShapeData::excluded
      self.uglySide.call(
          'ritual_set_26QQuick3DParticleSceneShape9ShapeData8excluded',
          value,
      )

    @excludedDirty.SET
    def _setExcludedDirty(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuick3DParticleSceneShape::ShapeData::excludedDirty'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('excludedDirty', value, bool)
      #  writes the data member bool
      #      QQuick3DParticleSceneShape::ShapeData::excludedDirty
      self.uglySide.call(
          'ritual_set_26QQuick3DParticleSceneShape9ShapeData13excludedDirty',
          value,
      )

    @sceneTransformConnection.SET
    def _setSceneTransformConnection(
        self,
        value: QMetaObject.Connection,
    ) -> None:
      """
      Writes Qt's data member 'QMetaObject::Connection
      QQuick3DParticleSceneShape::ShapeData::sceneTransformConnection'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QMetaObject.Connection):
        raise TypeException(
            'sceneTransformConnection', value, QMetaObject.Connection)
      #  writes the data member QMetaObject::Connection
      #      QQuick3DParticleSceneShape::ShapeData::sceneTransformConnection
      self.uglySide.call(
          'ritual_set_26QQuick3DParticleSceneShape9ShapeData24sceneTransfor'
          'mConnection',
          self._valueOf(value),
      )

    @visibilityConnection.SET
    def _setVisibilityConnection(
        self,
        value: QMetaObject.Connection,
    ) -> None:
      """
      Writes Qt's data member 'QMetaObject::Connection
      QQuick3DParticleSceneShape::ShapeData::visibilityConnection'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QMetaObject.Connection):
        raise TypeException(
            'visibilityConnection', value, QMetaObject.Connection)
      #  writes the data member QMetaObject::Connection
      #      QQuick3DParticleSceneShape::ShapeData::visibilityConnection
      self.uglySide.call(
          'ritual_set_26QQuick3DParticleSceneShape9ShapeData20visibilityCon'
          'nection',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ShapeData:
      """
      Gives a new QQuick3DParticleSceneShape::ShapeData made by Qt's copy
      constructor: a C++ QQuick3DParticleSceneShape::ShapeData of its own,
      which Python owns, holding what this one holds.
      """
      return QQuick3DParticleSceneShape.ShapeData(self)

    def __deepcopy__(self, memo: dict) -> ShapeData:
      """As '__copy__': C++ copies a QQuick3DParticleSceneShape::ShapeData whole."""
      return QQuick3DParticleSceneShape.ShapeData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleSceneShape::ShapeData::ShapeData()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlesceneshape-shapedata.html
      """
      #  QQuick3DParticleSceneShape::ShapeData::ShapeData()
      self._noteCreation(
          QQuick3DParticleSceneShape.ShapeData, lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN26QQuick3DParticleSceneShape9ShapeDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuick3DParticleSceneShape.ShapeData) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleSceneShape::ShapeData::ShapeData(const
      QQuick3DParticleSceneShape::ShapeData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlesceneshape-shapedata.html

      Parameters
      ----------

      other : QQuick3DParticleSceneShape.ShapeData
        Passed on as a value: Qt reads the C++
        QQuick3DParticleSceneShape::ShapeData, which stays Python's own.
      """
      #  QQuick3DParticleSceneShape::ShapeData::ShapeData(const
      #      QQuick3DParticleSceneShape::ShapeData &other)
      self._noteCreation(
          QQuick3DParticleSceneShape.ShapeData, lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN26QQuick3DParticleSceneShape9ShapeDataC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def clear(self) -> None:
      """
      Calls Qt's 'void QQuick3DParticleSceneShape::ShapeData::clear()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlesceneshape-shapedata.html#clear
      """
      #  void QQuick3DParticleSceneShape::ShapeData::clear()
      self.uglySide.call(
          'ritual_ZN26QQuick3DParticleSceneShape9ShapeData5clearEv',
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuick3DParticleSceneShape::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DParticleSceneShape::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN26QQuick3DParticleSceneShape2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleSceneShape'
  #  The signals Qt declares in QQuick3DParticleSceneShape, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'sceneChanged', 'sceneCenterChanged', 'sceneExtentsChanged',
      'shapeResolutionChanged', 'geometryChanged', 'excludedNodesChanged',
  )

  #  A C++ QQuick3DParticleSceneShape Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DParticleSceneShape'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleSceneShape, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_excludeList = Field()
  m_geometry = Field()
  m_root = Field()
  m_scene = Field()
  m_sceneData = Field()
  m_cachedNormal = Field()
  m_sceneCenter = Field()
  m_sceneExtents = Field()
  m_shapeResolution = Field()
  m_cachedIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_excludeList.GET
  def _getM_excludeList(self) -> QList[QQuick3DNode]:
    """
    Reads Qt's data member 'QList<QQuick3DNode *>
    QQuick3DParticleSceneShape::m_excludeList' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DParticleSceneShape. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuick3DNode *>
    #      QQuick3DParticleSceneShape::m_excludeList
    address = self.uglySide.call(
        'ritual_get_26QQuick3DParticleSceneShape13m_excludeList',
    )
    from ..QtQuick3D import QQuick3DNode
    return QList[QQuick3DNode]._cuteInside(address, self)

  @m_geometry.GET
  def _getM_geometry(self) -> Optional[QQuick3DGeometry]:
    """
    Reads Qt's data member 'QQuick3DGeometry *
    QQuick3DParticleSceneShape::m_geometry'.
    """
    #  reads the data member QQuick3DGeometry *
    #      QQuick3DParticleSceneShape::m_geometry
    address = self.uglySide.call(
        'ritual_get_26QQuick3DParticleSceneShape10m_geometry',
    )
    from ..QtQuick3D import QQuick3DGeometry
    return QQuick3DGeometry._cuteAt(address)

  @m_root.GET
  def _getM_root(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuick3DParticleSceneShape::m_root'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuick3DParticleSceneShape::m_root
    address = self.uglySide.call(
        'ritual_get_26QQuick3DParticleSceneShape6m_root',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_scene.GET
  def _getM_scene(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuick3DParticleSceneShape::m_scene'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuick3DParticleSceneShape::m_scene
    address = self.uglySide.call(
        'ritual_get_26QQuick3DParticleSceneShape7m_scene',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_sceneData.GET
  def _getM_sceneData(self) -> ShapeData:
    """
    Reads Qt's data member 'QQuick3DParticleSceneShape::ShapeData
    QQuick3DParticleSceneShape::m_sceneData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DParticleSceneShape. It keeps this object alive while it is held.
    """
    #  reads the data member ShapeData
    #      QQuick3DParticleSceneShape::m_sceneData
    address = self.uglySide.call(
        'ritual_get_26QQuick3DParticleSceneShape11m_sceneData',
    )
    return QQuick3DParticleSceneShape.ShapeData._cuteInside(address, self)

  @m_cachedNormal.GET
  def _getM_cachedNormal(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleSceneShape::m_cachedNormal' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DParticleSceneShape. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleSceneShape::m_cachedNormal
    address = self.uglySide.call(
        'ritual_get_26QQuick3DParticleSceneShape14m_cachedNormal',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_sceneCenter.GET
  def _getM_sceneCenter(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleSceneShape::m_sceneCenter' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DParticleSceneShape. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleSceneShape::m_sceneCenter
    address = self.uglySide.call(
        'ritual_get_26QQuick3DParticleSceneShape13m_sceneCenter',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_sceneExtents.GET
  def _getM_sceneExtents(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleSceneShape::m_sceneExtents' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DParticleSceneShape. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleSceneShape::m_sceneExtents
    address = self.uglySide.call(
        'ritual_get_26QQuick3DParticleSceneShape14m_sceneExtents',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_shapeResolution.GET
  def _getM_shapeResolution(self) -> float:
    """
    Reads Qt's data member 'float
    QQuick3DParticleSceneShape::m_shapeResolution'.
    """
    #  reads the data member float
    #      QQuick3DParticleSceneShape::m_shapeResolution
    return self.uglySide.call(
        'ritual_get_26QQuick3DParticleSceneShape17m_shapeResolution',
    )

  @m_cachedIndex.GET
  def _getM_cachedIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleSceneShape::m_cachedIndex'.
    """
    #  reads the data member int QQuick3DParticleSceneShape::m_cachedIndex
    return self.uglySide.call(
        'ritual_get_26QQuick3DParticleSceneShape13m_cachedIndex',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DParticleSceneShape::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DParticleSceneShape::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuick3DParticleSceneShape10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def scene(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuick3DParticleSceneShape::scene() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#scene

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuick3DParticleSceneShape::scene() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuick3DParticleSceneShape5sceneEv',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def sceneCenter(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DParticleSceneShape::sceneCenter() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#sceneCenter

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleSceneShape::sceneCenter() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuick3DParticleSceneShape11sceneCenterEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def sceneExtents(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DParticleSceneShape::sceneExtents() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#sceneExtents

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleSceneShape::sceneExtents() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuick3DParticleSceneShape12sceneExtentsEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def shapeResolution(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleSceneShape::shapeResolution() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#shapeResolution
    """
    #  float QQuick3DParticleSceneShape::shapeResolution() const
    return self.uglySide.call(
        'ritual_ZNK26QQuick3DParticleSceneShape15shapeResolutionEv',
    )

  def geometry(self) -> Optional[QQuick3DGeometry]:
    """
    Calls Qt's 'QQuick3DGeometry *QQuick3DParticleSceneShape::geometry()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#geometry

    Returns
    -------

    Optional[QQuick3DGeometry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DGeometry *QQuick3DParticleSceneShape::geometry() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuick3DParticleSceneShape8geometryEv',
    )
    from ..QtQuick3D import QQuick3DGeometry
    return QQuick3DGeometry._cuteAt(address)

  def excludedNodes(self) -> QList[QQuick3DNode]:
    """
    Calls Qt's 'QList<QQuick3DNode *>
    QQuick3DParticleSceneShape::excludedNodes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#excludedNodes

    Returns
    -------

    QList[QQuick3DNode]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuick3DNode *> QQuick3DParticleSceneShape::excludedNodes()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK26QQuick3DParticleSceneShape13excludedNodesEv',
    )
    from ..QtQuick3D import QQuick3DNode
    return QList[QQuick3DNode]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_excludeList.SET
  def _setM_excludeList(self, value: QList[QQuick3DNode]) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DNode *>
    QQuick3DParticleSceneShape::m_excludeList'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DNode](value)
    if not isinstance(value, QList[QQuick3DNode]):
      raise TypeException('m_excludeList', value, QList[QQuick3DNode])
    #  writes the data member QList<QQuick3DNode *>
    #      QQuick3DParticleSceneShape::m_excludeList
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleSceneShape13m_excludeList',
        self._valueOf(value),
    )

  @m_geometry.SET
  def _setM_geometry(self, value: QQuick3DGeometry) -> None:
    """
    Writes Qt's data member 'QQuick3DGeometry *
    QQuick3DParticleSceneShape::m_geometry'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DGeometry
    if not isinstance(value, (QQuick3DGeometry, NoneType)):
      raise TypeException('m_geometry', value, QQuick3DGeometry, NoneType)
    #  writes the data member QQuick3DGeometry *
    #      QQuick3DParticleSceneShape::m_geometry
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleSceneShape10m_geometry',
        self._addressOf(value),
    )

  @m_root.SET
  def _setM_root(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuick3DParticleSceneShape::m_root'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_root', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuick3DParticleSceneShape::m_root
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleSceneShape6m_root',
        self._addressOf(value),
    )

  @m_scene.SET
  def _setM_scene(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuick3DParticleSceneShape::m_scene'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_scene', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuick3DParticleSceneShape::m_scene
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleSceneShape7m_scene',
        self._addressOf(value),
    )

  @m_sceneData.SET
  def _setM_sceneData(self, value: ShapeData) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleSceneShape::ShapeData
    QQuick3DParticleSceneShape::m_sceneData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DParticleSceneShape.ShapeData):
      raise TypeException(
          'm_sceneData', value, QQuick3DParticleSceneShape.ShapeData)
    #  writes the data member ShapeData
    #      QQuick3DParticleSceneShape::m_sceneData
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleSceneShape11m_sceneData',
        self._valueOf(value),
    )

  @m_cachedNormal.SET
  def _setM_cachedNormal(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleSceneShape::m_cachedNormal'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_cachedNormal', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleSceneShape::m_cachedNormal
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleSceneShape14m_cachedNormal',
        self._valueOf(value),
    )

  @m_sceneCenter.SET
  def _setM_sceneCenter(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleSceneShape::m_sceneCenter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_sceneCenter', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleSceneShape::m_sceneCenter
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleSceneShape13m_sceneCenter',
        self._valueOf(value),
    )

  @m_sceneExtents.SET
  def _setM_sceneExtents(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleSceneShape::m_sceneExtents'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_sceneExtents', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleSceneShape::m_sceneExtents
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleSceneShape14m_sceneExtents',
        self._valueOf(value),
    )

  @m_shapeResolution.SET
  def _setM_shapeResolution(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DParticleSceneShape::m_shapeResolution'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shapeResolution', value, int, float)
    #  writes the data member float
    #      QQuick3DParticleSceneShape::m_shapeResolution
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleSceneShape17m_shapeResolution', value,
    )

  @m_cachedIndex.SET
  def _setM_cachedIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleSceneShape::m_cachedIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cachedIndex', value, int)
    #  writes the data member int QQuick3DParticleSceneShape::m_cachedIndex
    self.uglySide.call(
        'ritual_set_26QQuick3DParticleSceneShape13m_cachedIndex', value,
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def setScene(self, scene: Optional[QQuick3DNode]) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSceneShape::setScene(QQuick3DNode
    *scene)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#setScene

    Parameters
    ----------

    scene : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSceneShape::setScene(QQuick3DNode *scene)
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape8setSceneEP12QQuick3DNode',
        self._addressOf(scene),
    )

  @overload(QVector3D)
  def setSceneCenter(self, extents: QVector3D) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSceneShape::setSceneCenter(const
    QVector3D &extents)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#setSceneCenter

    Parameters
    ----------

    extents : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuick3DParticleSceneShape::setSceneCenter(const QVector3D
    #      &extents)
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape14setSceneCenterERK9QVector3D',
        self._valueOf(extents),
    )

  @overload(QVector3D)
  def setSceneExtents(self, extents: QVector3D) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSceneShape::setSceneExtents(const
    QVector3D &extents)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#setSceneExtents

    Parameters
    ----------

    extents : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuick3DParticleSceneShape::setSceneExtents(const QVector3D
    #      &extents)
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape15setSceneExtentsERK9QVector3'
        'D',
        self._valueOf(extents),
    )

  @overload(float)
  def setShapeResolution(self, resolution: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSceneShape::setShapeResolution(float
    resolution)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#setShapeResolution

    Parameters
    ----------

    resolution : float
      Passed on as it is.
    """
    #  void QQuick3DParticleSceneShape::setShapeResolution(float resolution)
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape18setShapeResolutionEf',
        resolution,
    )

  @overload(QList[QQuick3DNode])
  def setExcludedNodes(self, nodes: QList[QQuick3DNode]) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSceneShape::setExcludedNodes(const
    QList<QQuick3DNode *> &nodes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#setExcludedNodes

    Parameters
    ----------

    nodes : QList[QQuick3DNode]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuick3DParticleSceneShape::setExcludedNodes(const
    #      QList<QQuick3DNode *> &nodes)
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape16setExcludedNodesERK5QListIP'
        '12QQuick3DNodeE',
        self._valueOf(nodes),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DParticleSceneShape::QQuick3DParticleSceneShape(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DParticleSceneShape::QQuick3DParticleSceneShape(QObject
    #      *parent)
    self._noteCreation(QQuick3DParticleSceneShape, lambda: Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN26QQuick3DParticleSceneShapeC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(int)
  def getPosition(self, particleIndex: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DParticleSceneShape::getPosition(int
    particleIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#getPosition

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleSceneShape::getPosition(int particleIndex)
    ritual = 'ritual_ZN26QQuick3DParticleSceneShape11getPositionEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN26QQuick3DParticleSceneShape11getPositionEi'
    address = self.uglySide.call(ritual, particleIndex)
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(int)
  def getSurfaceNormal(self, particleIndex: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DParticleSceneShape::getSurfaceNormal(int
    particleIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#getSurfaceNormal

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleSceneShape::getSurfaceNormal(int
    #      particleIndex)
    ritual = 'ritual_ZN26QQuick3DParticleSceneShape16getSurfaceNormalEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuick3DParticleSceneShape16getSurfaceNormalEi')
    address = self.uglySide.call(ritual, particleIndex)
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def sceneChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSceneShape::sceneChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#sceneChanged
    """
    #  void QQuick3DParticleSceneShape::sceneChanged()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape12sceneChangedEv',
    )

  def sceneCenterChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSceneShape::sceneCenterChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#sceneCenterChanged
    """
    #  void QQuick3DParticleSceneShape::sceneCenterChanged()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape18sceneCenterChangedEv',
    )

  def sceneExtentsChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSceneShape::sceneExtentsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html
    """
    #  void QQuick3DParticleSceneShape::sceneExtentsChanged()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape19sceneExtentsChangedEv',
    )

  def shapeResolutionChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSceneShape::shapeResolutionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html
    """
    #  void QQuick3DParticleSceneShape::shapeResolutionChanged()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape22shapeResolutionChangedEv',
    )

  def geometryChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSceneShape::geometryChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#geometryChanged
    """
    #  void QQuick3DParticleSceneShape::geometryChanged()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape15geometryChangedEv',
    )

  def excludedNodesChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSceneShape::excludedNodesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html
    """
    #  void QQuick3DParticleSceneShape::excludedNodesChanged()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape20excludedNodesChangedEv',
    )

  @overload(int)
  def randomPositionModel(self, particleIndex: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DParticleSceneShape::randomPositionModel(int
    particleIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleSceneShape::randomPositionModel(int
    #      particleIndex)
    address = self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape19randomPositionModelEi',
        particleIndex,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def createShapeData(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSceneShape::createShapeData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#createShapeData
    """
    #  void QQuick3DParticleSceneShape::createShapeData()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape15createShapeDataEv',
    )

  def clearModelVertexPositions(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSceneShape::clearModelVertexPositions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html
    """
    #  void QQuick3DParticleSceneShape::clearModelVertexPositions()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape25clearModelVertexPositionsEv',
    )

  def calculateModelVertexPositions(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSceneShape::calculateModelVertexPositions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html
    """
    #  void QQuick3DParticleSceneShape::calculateModelVertexPositions()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape29calculateModelVertexPositio'
        'nsEv',
    )

  @overload(QList[QVector3D])
  def excludeTriangles(self, list: QList[QVector3D]) -> QList[QVector3D]:
    """
    Calls Qt's 'QList<QVector3D>
    QQuick3DParticleSceneShape::excludeTriangles(const QList<QVector3D>
    &list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#excludeTriangles

    Parameters
    ----------

    list : QList[QVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QList[QVector3D]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QVector3D> QQuick3DParticleSceneShape::excludeTriangles(const
    #      QList<QVector3D> &list)
    address = self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape16excludeTrianglesERK5QListI9'
        'QVector3DE',
        self._valueOf(list),
    )
    from ..QtGui import QVector3D
    return QList[QVector3D]._cuteOwning(address)

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSceneShape::updateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#updateGeometry
    """
    #  void QQuick3DParticleSceneShape::updateGeometry()
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape14updateGeometryEv',
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def isVisibleRecursive(self, node: Optional[QQuick3DNode]) -> bool:
    """
    Calls Qt's 'bool
    QQuick3DParticleSceneShape::isVisibleRecursive(QQuick3DNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#isVisibleRecursive

    Parameters
    ----------

    node : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuick3DParticleSceneShape::isVisibleRecursive(QQuick3DNode
    #      *node)
    return self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape18isVisibleRecursiveEP12QQuic'
        'k3DNode',
        self._addressOf(node),
    )

  @overload(QQuick3DModel)
  @overload(NoneType)
  def isExcluded(self, model: Optional[QQuick3DModel]) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleSceneShape::isExcluded(QQuick3DModel
    *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#isExcluded

    Parameters
    ----------

    model : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuick3DParticleSceneShape::isExcluded(QQuick3DModel *model)
    return self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape10isExcludedEP13QQuick3DModel',
        self._addressOf(model),
    )

  @overload()
  @overload(bool)
  @overload(bool, bool)
  def markDirty(
      self,
      dirty: bool = True,
      excludeDirty: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSceneShape::markDirty(bool dirty, bool
    excludeDirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesceneshape.html#markDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    excludeDirty : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuick3DParticleSceneShape::markDirty(bool dirty, bool
    #      excludeDirty)
    self.uglySide.call(
        'ritual_ZN26QQuick3DParticleSceneShape9markDirtyEbb',
        dirty, excludeDirty,
    )
