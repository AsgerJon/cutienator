"""
QSSGRenderableObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderableObject to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuick3DUtils import QSSGDepthDrawMode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtGui import QVector3D
  from ..QtQuick3DUtils import QSSGBounds3
  from . import QSSGRenderableObjectFlags
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGBounds3 = WAIT['QSSGBounds3']
  QSSGRenderableObjectFlags = WAIT['QSSGRenderableObjectFlags']
  QVector3D = WAIT['QVector3D']


class QSSGRenderableObject(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderableObject: a plain Python object standing
  in front of one C++ QSSGRenderableObject.

  What exists
  -----------

  No function of Qt's QSSGRenderableObject yet. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QSSGRenderableObject
  that Python can read are attributes, 12 in all: 'bounds', 'globalBounds',
  'globalBoundsInstancing', 'renderableFlags', 'worldCenterPoint',
  'depthBiasSq', 'camdistSq', 'depthWriteMode', 'type', 'instancingLodMin',
  'instancingLodMax', 'isInstanced'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  4 of the 5 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderableObject is created at the first use, not by
    'QSSGRenderableObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderableObject.
  """

  #  The enums Qt writes inside QSSGRenderableObject, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderableObject::Type' of Qt, with the 3 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    DefaultMaterialMeshSubset = Kee[int](0)
    CustomMaterialMeshSubset = Kee[int](1)
    Particles = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderableObject'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderableObject, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  bounds = Field()
  globalBounds = Field()
  globalBoundsInstancing = Field()
  renderableFlags = Field()
  worldCenterPoint = Field()
  depthBiasSq = Field()
  camdistSq = Field()
  depthWriteMode = Field()
  type = Field()
  instancingLodMin = Field()
  instancingLodMax = Field()
  isInstanced = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bounds.GET
  def _getBounds(self) -> QSSGBounds3:
    """
    Reads Qt's data member 'const QSSGBounds3 &
    QSSGRenderableObject::bounds'.
    """
    #  reads the data member const QSSGBounds3 & QSSGRenderableObject::bounds
    address = self.uglySide.call('ritual_get_20QSSGRenderableObject6bounds')
    from ..QtQuick3DUtils import QSSGBounds3
    return QSSGBounds3._cuteOwning(address)

  @globalBounds.GET
  def _getGlobalBounds(self) -> QSSGBounds3:
    """
    Reads Qt's data member 'QSSGBounds3 QSSGRenderableObject::globalBounds'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderableObject. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGBounds3 QSSGRenderableObject::globalBounds
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderableObject12globalBounds',
    )
    from ..QtQuick3DUtils import QSSGBounds3
    return QSSGBounds3._cuteInside(address, self)

  @globalBoundsInstancing.GET
  def _getGlobalBoundsInstancing(self) -> QSSGBounds3:
    """
    Reads Qt's data member 'QSSGBounds3
    QSSGRenderableObject::globalBoundsInstancing' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderableObject. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGBounds3
    #      QSSGRenderableObject::globalBoundsInstancing
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderableObject22globalBoundsInstancing',
    )
    from ..QtQuick3DUtils import QSSGBounds3
    return QSSGBounds3._cuteInside(address, self)

  @renderableFlags.GET
  def _getRenderableFlags(self) -> QSSGRenderableObjectFlags:
    """
    Reads Qt's data member 'QSSGRenderableObjectFlags
    QSSGRenderableObject::renderableFlags' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGRenderableObject. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderableObjectFlags
    #      QSSGRenderableObject::renderableFlags
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderableObject15renderableFlags',
    )
    from . import QSSGRenderableObjectFlags
    return QSSGRenderableObjectFlags._cuteInside(address, self)

  @worldCenterPoint.GET
  def _getWorldCenterPoint(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderableObject::worldCenterPoint'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderableObject. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QSSGRenderableObject::worldCenterPoint
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderableObject16worldCenterPoint',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @depthBiasSq.GET
  def _getDepthBiasSq(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderableObject::depthBiasSq'.
    """
    #  reads the data member float QSSGRenderableObject::depthBiasSq
    return self.uglySide.call(
        'ritual_get_20QSSGRenderableObject11depthBiasSq',
    )

  @camdistSq.GET
  def _getCamdistSq(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderableObject::camdistSq'.
    """
    #  reads the data member float QSSGRenderableObject::camdistSq
    return self.uglySide.call('ritual_get_20QSSGRenderableObject9camdistSq')

  @depthWriteMode.GET
  def _getDepthWriteMode(self) -> QSSGDepthDrawMode:
    """
    Reads Qt's data member 'QSSGDepthDrawMode
    QSSGRenderableObject::depthWriteMode'.
    """
    #  reads the data member QSSGDepthDrawMode
    #      QSSGRenderableObject::depthWriteMode
    return QSSGDepthDrawMode(self.uglySide.call(
        'ritual_get_20QSSGRenderableObject14depthWriteMode',
    ))

  @type.GET
  def _getType(self) -> Type:
    """
    Reads Qt's data member 'QSSGRenderableObject::Type
    QSSGRenderableObject::type'.
    """
    #  reads the data member const Type QSSGRenderableObject::type
    return QSSGRenderableObject.Type(self.uglySide.call(
        'ritual_get_20QSSGRenderableObject4type',
    ))

  @instancingLodMin.GET
  def _getInstancingLodMin(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderableObject::instancingLodMin'.
    """
    #  reads the data member float QSSGRenderableObject::instancingLodMin
    return self.uglySide.call(
        'ritual_get_20QSSGRenderableObject16instancingLodMin',
    )

  @instancingLodMax.GET
  def _getInstancingLodMax(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderableObject::instancingLodMax'.
    """
    #  reads the data member float QSSGRenderableObject::instancingLodMax
    return self.uglySide.call(
        'ritual_get_20QSSGRenderableObject16instancingLodMax',
    )

  @isInstanced.GET
  def _getIsInstanced(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderableObject::isInstanced'.
    """
    #  reads the data member bool QSSGRenderableObject::isInstanced
    return self.uglySide.call(
        'ritual_get_20QSSGRenderableObject11isInstanced',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @globalBounds.SET
  def _setGlobalBounds(self, value: QSSGBounds3) -> None:
    """
    Writes Qt's data member 'QSSGBounds3 QSSGRenderableObject::globalBounds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGBounds3
    if not isinstance(value, QSSGBounds3):
      raise TypeException('globalBounds', value, QSSGBounds3)
    #  writes the data member QSSGBounds3 QSSGRenderableObject::globalBounds
    self.uglySide.call(
        'ritual_set_20QSSGRenderableObject12globalBounds',
        self._valueOf(value),
    )

  @globalBoundsInstancing.SET
  def _setGlobalBoundsInstancing(self, value: QSSGBounds3) -> None:
    """
    Writes Qt's data member 'QSSGBounds3
    QSSGRenderableObject::globalBoundsInstancing'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGBounds3
    if not isinstance(value, QSSGBounds3):
      raise TypeException('globalBoundsInstancing', value, QSSGBounds3)
    #  writes the data member QSSGBounds3
    #      QSSGRenderableObject::globalBoundsInstancing
    self.uglySide.call(
        'ritual_set_20QSSGRenderableObject22globalBoundsInstancing',
        self._valueOf(value),
    )

  @renderableFlags.SET
  def _setRenderableFlags(self, value: QSSGRenderableObjectFlags) -> None:
    """
    Writes Qt's data member 'QSSGRenderableObjectFlags
    QSSGRenderableObject::renderableFlags'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderableObjectFlags
    if not isinstance(value, QSSGRenderableObjectFlags):
      raise TypeException(
          'renderableFlags', value, QSSGRenderableObjectFlags)
    #  writes the data member QSSGRenderableObjectFlags
    #      QSSGRenderableObject::renderableFlags
    self.uglySide.call(
        'ritual_set_20QSSGRenderableObject15renderableFlags',
        self._valueOf(value),
    )

  @worldCenterPoint.SET
  def _setWorldCenterPoint(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QSSGRenderableObject::worldCenterPoint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('worldCenterPoint', value, QVector3D)
    #  writes the data member QVector3D
    #      QSSGRenderableObject::worldCenterPoint
    self.uglySide.call(
        'ritual_set_20QSSGRenderableObject16worldCenterPoint',
        self._valueOf(value),
    )

  @depthBiasSq.SET
  def _setDepthBiasSq(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderableObject::depthBiasSq'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('depthBiasSq', value, int, float)
    #  writes the data member float QSSGRenderableObject::depthBiasSq
    self.uglySide.call(
        'ritual_set_20QSSGRenderableObject11depthBiasSq', value,
    )

  @camdistSq.SET
  def _setCamdistSq(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderableObject::camdistSq'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('camdistSq', value, int, float)
    #  writes the data member float QSSGRenderableObject::camdistSq
    self.uglySide.call('ritual_set_20QSSGRenderableObject9camdistSq', value)

  @depthWriteMode.SET
  def _setDepthWriteMode(self, value: QSSGDepthDrawMode) -> None:
    """
    Writes Qt's data member 'QSSGDepthDrawMode
    QSSGRenderableObject::depthWriteMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGDepthDrawMode):
      raise TypeException('depthWriteMode', value, QSSGDepthDrawMode)
    #  writes the data member QSSGDepthDrawMode
    #      QSSGRenderableObject::depthWriteMode
    self.uglySide.call(
        'ritual_set_20QSSGRenderableObject14depthWriteMode', value.value,
    )

  @instancingLodMin.SET
  def _setInstancingLodMin(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderableObject::instancingLodMin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('instancingLodMin', value, int, float)
    #  writes the data member float QSSGRenderableObject::instancingLodMin
    self.uglySide.call(
        'ritual_set_20QSSGRenderableObject16instancingLodMin', value,
    )

  @instancingLodMax.SET
  def _setInstancingLodMax(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderableObject::instancingLodMax'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('instancingLodMax', value, int, float)
    #  writes the data member float QSSGRenderableObject::instancingLodMax
    self.uglySide.call(
        'ritual_set_20QSSGRenderableObject16instancingLodMax', value,
    )

  @isInstanced.SET
  def _setIsInstanced(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderableObject::isInstanced'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isInstanced', value, bool)
    #  writes the data member bool QSSGRenderableObject::isInstanced
    self.uglySide.call(
        'ritual_set_20QSSGRenderableObject11isInstanced', value,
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

  @overload(Type, QSSGRenderableObjectFlags, QVector3D, QSSGBounds3, float)
  @overload(
      Type, QSSGRenderableObjectFlags, QVector3D, QSSGBounds3, float, float,
  )
  @overload(
      Type, QSSGRenderableObjectFlags, QVector3D, QSSGBounds3, float, float,
      float,
  )
  def __init__(
      self,
      ty: Type,
      inFlags: QSSGRenderableObjectFlags,
      inWorldCenterPt: QVector3D,
      inBounds: QSSGBounds3,
      inDepthBias: float,
      inMinThreshold: float = -1.0,
      inMaxThreshold: float = -1.0,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderableObject::QSSGRenderableObject(Type ty,
    QSSGRenderableObjectFlags inFlags, const QVector3D &inWorldCenterPt,
    const QSSGBounds3 &inBounds, float inDepthBias, float inMinThreshold,
    float inMaxThreshold)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderableobject.html#QSSGRenderableObject

    Parameters
    ----------

    ty : Type
      Passed on as its number.

    inFlags : QSSGRenderableObjectFlags
      Passed on as a value: Qt reads the C++ QSSGRenderableObjectFlags, which
      stays Python's own.

    inWorldCenterPt : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    inBounds : QSSGBounds3
      Passed on as a value: Qt reads the C++ QSSGBounds3, which stays
      Python's own.

    inDepthBias : float
      Passed on as it is.

    inMinThreshold : float
      Passed on as it is. May be left out, as in Qt: it is then -1.0.

    inMaxThreshold : float
      Passed on as it is. May be left out, as in Qt: it is then -1.0.
    """
    #  QSSGRenderableObject::QSSGRenderableObject(Type ty,
    #      QSSGRenderableObjectFlags inFlags, const QVector3D
    #      &inWorldCenterPt, const QSSGBounds3 &inBounds, float inDepthBias,
    #      float inMinThreshold, float inMaxThreshold)
    self._noteCreation(QSSGRenderableObject, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN20QSSGRenderableObjectC1ENS_4TypeE25QSSGRenderableObjectF'
        'lagsRK9QVector3DRK11QSSGBounds3fff', ty.value,
        self._valueOf(inFlags), self._valueOf(inWorldCenterPt),
        self._valueOf(inBounds), inDepthBias, inMinThreshold,
        inMaxThreshold))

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
