"""
QSSGRenderRay binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderray_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderRay to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick3DUtils import QSSGCullFaceMode
from . import QSSGRenderBasisPlanes

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtGui import QMatrix4x4, QVector2D, QVector3D
  from ..QtQuick3DUtils import QSSGBounds3, QSSGMeshBVHNode, QSSGPlane
  from . import QSSGRenderMesh
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QSSGBounds3 = WAIT['QSSGBounds3']
  QSSGMeshBVHNode = WAIT['QSSGMeshBVHNode']
  QSSGPlane = WAIT['QSSGPlane']
  QSSGRenderMesh = WAIT['QSSGRenderMesh']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderRay(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderRay: a plain Python object standing in
  front of one C++ QSSGRenderRay.

  C++ hands a QSSGRenderRay around as a copy, so every C++ QSSGRenderRay
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGRenderRay that has a ritual and that Python can
  call so far, 8 names in all: 'intersect', 'triangleIntersect',
  'createRayData', 'createIntersectionResult', 'intersectWithAABBv2',
  'intersectWithBVH', 'relative', 'relativeXY'. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QSSGRenderRay that
  Python can read are attributes, 2 in all: 'origin', 'direction'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVector<IntersectionResult>
    QSSGRenderRay::intersectWithBVHTriangles(const RayData &data, const
    std::vector<QSSGMeshBVHTriangle> &bvhTriangles, int triangleOffset, int
    triangleCount, QSSGCullFaceMode cullMode)': names
    'std::vector<QSSGMeshBVHTriangle>', which has no cute class yet.
  - Qt's 'QSSGRenderRay::~QSSGRenderRay()': the destructor: Python removes
    its C++ QSSGRenderRay by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRenderRay is created at the first use, not by
    'QSSGRenderRay(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderRay back gives a copy the ritual made for
    Python, in a new cute QSSGRenderRay.
  - Each name of Qt's QSSGRenderRay that has no cute function yet,
    'intersectWithBVHTriangles', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QSSGRenderRay, each a class in here as in
  #  C++.

  class HitResult(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderRay::HitResult: a plain Python object
    standing in front of one C++ QSSGRenderRay::HitResult.

    C++ hands a QSSGRenderRay::HitResult around as a copy, so every C++
    QSSGRenderRay::HitResult behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QSSGRenderRay::HitResult that has a ritual and
    that Python can call so far, 1 name in all: 'intersects'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGRenderRay::HitResult that Python can read are attributes, 3 in all:
    'min', 'max', 'bounds'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderRay::HitResult::~HitResult()': the destructor: Python
      removes its C++ QSSGRenderRay::HitResult by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGRenderRay::HitResult is created at the first use, not by
      'QSSGRenderRay::HitResult(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderRay::HitResult back gives a copy the
      ritual made for Python, in a new cute QSSGRenderRay::HitResult.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderRay::HitResult'

    #  Qt's '~QSSGRenderRay::HitResult()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGRenderRay::HitResult behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QSSGRenderRay9HitResultD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderRay::HitResult, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    min = Field()
    max = Field()
    bounds = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @min.GET
    def _getMin(self) -> float:
      """
      Reads Qt's data member 'float QSSGRenderRay::HitResult::min'.
      """
      #  reads the data member float QSSGRenderRay::HitResult::min
      return self.uglySide.call('ritual_get_13QSSGRenderRay9HitResult3min')

    @max.GET
    def _getMax(self) -> float:
      """
      Reads Qt's data member 'float QSSGRenderRay::HitResult::max'.
      """
      #  reads the data member float QSSGRenderRay::HitResult::max
      return self.uglySide.call('ritual_get_13QSSGRenderRay9HitResult3max')

    @bounds.GET
    def _getBounds(self) -> Optional[QSSGBounds3]:
      """
      Reads Qt's data member 'const QSSGBounds3 *
      QSSGRenderRay::HitResult::bounds'.
      """
      #  reads the data member const QSSGBounds3 *
      #      QSSGRenderRay::HitResult::bounds
      address = self.uglySide.call(
          'ritual_get_13QSSGRenderRay9HitResult6bounds',
      )
      from ..QtQuick3DUtils import QSSGBounds3
      return QSSGBounds3._cuteAt(address)

    def intersects(self) -> bool:
      """
      Calls Qt's 'bool QSSGRenderRay::HitResult::intersects() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderray-hitresult.html#intersects
      """
      #  bool QSSGRenderRay::HitResult::intersects() const
      return self.uglySide.call(
          'ritual_ZNK13QSSGRenderRay9HitResult10intersectsEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @min.SET
    def _setMin(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSSGRenderRay::HitResult::min'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('min', value, int, float)
      #  writes the data member float QSSGRenderRay::HitResult::min
      self.uglySide.call('ritual_set_13QSSGRenderRay9HitResult3min', value)

    @max.SET
    def _setMax(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSSGRenderRay::HitResult::max'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('max', value, int, float)
      #  writes the data member float QSSGRenderRay::HitResult::max
      self.uglySide.call('ritual_set_13QSSGRenderRay9HitResult3max', value)

    @bounds.SET
    def _setBounds(self, value: QSSGBounds3) -> None:
      """
      Writes Qt's data member 'const QSSGBounds3 *
      QSSGRenderRay::HitResult::bounds'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtQuick3DUtils import QSSGBounds3
      if not isinstance(value, (QSSGBounds3, NoneType)):
        raise TypeException('bounds', value, QSSGBounds3, NoneType)
      #  writes the data member const QSSGBounds3 *
      #      QSSGRenderRay::HitResult::bounds
      self.uglySide.call(
          'ritual_set_13QSSGRenderRay9HitResult6bounds',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> HitResult:
      """
      Gives a new QSSGRenderRay::HitResult made by Qt's copy constructor: a
      C++ QSSGRenderRay::HitResult of its own, which Python owns, holding
      what this one holds.
      """
      return QSSGRenderRay.HitResult(self)

    def __deepcopy__(self, memo: dict) -> HitResult:
      """As '__copy__': C++ copies a QSSGRenderRay::HitResult whole."""
      return QSSGRenderRay.HitResult(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QSSGRenderRay::HitResult::HitResult()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderray-hitresult.html#HitResult
      """
      #  QSSGRenderRay::HitResult::HitResult()
      self._noteCreation(QSSGRenderRay.HitResult, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender', 'ritual_ZN13QSSGRenderRay9HitResultC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSSGRenderRay.HitResult) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderRay::HitResult::HitResult(const QSSGRenderRay::HitResult
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderray-hitresult.html#HitResult

      Parameters
      ----------

      other : QSSGRenderRay.HitResult
        Passed on as a value: Qt reads the C++ QSSGRenderRay::HitResult,
        which stays Python's own.
      """
      #  QSSGRenderRay::HitResult::HitResult(const QSSGRenderRay::HitResult
      #      &other)
      self._noteCreation(QSSGRenderRay.HitResult, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender',
          'ritual_ZN13QSSGRenderRay9HitResultC1ERKS0_',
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

  class IntersectionResult(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderRay::IntersectionResult: a plain Python
    object standing in front of one C++ QSSGRenderRay::IntersectionResult.

    C++ hands a QSSGRenderRay::IntersectionResult around as a copy, so every
    C++ QSSGRenderRay::IntersectionResult behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSSGRenderRay::IntersectionResult yet. It can be made
    from Python, in 3 ways; see '__init__'. The data members of Qt's
    QSSGRenderRay::IntersectionResult that Python can read are attributes, 7
    in all: 'intersects', 'rayLengthSquared', 'relXY', 'scenePosition',
    'localPosition', 'faceNormal', 'sceneFaceNormal'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderRay::IntersectionResult::~IntersectionResult()': the
      destructor: Python removes its C++ QSSGRenderRay::IntersectionResult by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGRenderRay::IntersectionResult is created at the first use,
      not by 'QSSGRenderRay::IntersectionResult(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderRay::IntersectionResult back gives a copy
      the ritual made for Python, in a new cute
      QSSGRenderRay::IntersectionResult.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QVector2D = WAIT['QVector2D']
      QVector3D = WAIT['QVector3D']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderRay::IntersectionResult'

    #  Qt's '~QSSGRenderRay::IntersectionResult()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGRenderRay::IntersectionResult
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QSSGRenderRay18IntersectionResultD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderRay::IntersectionResult, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    intersects = Field()
    rayLengthSquared = Field()
    relXY = Field()
    scenePosition = Field()
    localPosition = Field()
    faceNormal = Field()
    sceneFaceNormal = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @intersects.GET
    def _getIntersects(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSSGRenderRay::IntersectionResult::intersects'.
      """
      #  reads the data member bool
      #      QSSGRenderRay::IntersectionResult::intersects
      return self.uglySide.call(
          'ritual_get_13QSSGRenderRay18IntersectionResult10intersects',
      )

    @rayLengthSquared.GET
    def _getRayLengthSquared(self) -> float:
      """
      Reads Qt's data member 'float
      QSSGRenderRay::IntersectionResult::rayLengthSquared'.
      """
      #  reads the data member float
      #      QSSGRenderRay::IntersectionResult::rayLengthSquared
      return self.uglySide.call(
          'ritual_get_13QSSGRenderRay18IntersectionResult16rayLengthSquared',
      )

    @relXY.GET
    def _getRelXY(self) -> QVector2D:
      """
      Reads Qt's data member 'QVector2D
      QSSGRenderRay::IntersectionResult::relXY' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGRenderRay::IntersectionResult. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVector2D
      #      QSSGRenderRay::IntersectionResult::relXY
      address = self.uglySide.call(
          'ritual_get_13QSSGRenderRay18IntersectionResult5relXY',
      )
      from ..QtGui import QVector2D
      return QVector2D._cuteInside(address, self)

    @scenePosition.GET
    def _getScenePosition(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QSSGRenderRay::IntersectionResult::scenePosition' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSSGRenderRay::IntersectionResult. It keeps this object
      alive while it is held.
      """
      #  reads the data member QVector3D
      #      QSSGRenderRay::IntersectionResult::scenePosition
      address = self.uglySide.call(
          'ritual_get_13QSSGRenderRay18IntersectionResult13scenePosition',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @localPosition.GET
    def _getLocalPosition(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QSSGRenderRay::IntersectionResult::localPosition' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSSGRenderRay::IntersectionResult. It keeps this object
      alive while it is held.
      """
      #  reads the data member QVector3D
      #      QSSGRenderRay::IntersectionResult::localPosition
      address = self.uglySide.call(
          'ritual_get_13QSSGRenderRay18IntersectionResult13localPosition',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @faceNormal.GET
    def _getFaceNormal(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QSSGRenderRay::IntersectionResult::faceNormal' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGRenderRay::IntersectionResult. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVector3D
      #      QSSGRenderRay::IntersectionResult::faceNormal
      address = self.uglySide.call(
          'ritual_get_13QSSGRenderRay18IntersectionResult10faceNormal',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @sceneFaceNormal.GET
    def _getSceneFaceNormal(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QSSGRenderRay::IntersectionResult::sceneFaceNormal' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSSGRenderRay::IntersectionResult. It keeps this object
      alive while it is held.
      """
      #  reads the data member QVector3D
      #      QSSGRenderRay::IntersectionResult::sceneFaceNormal
      address = self.uglySide.call(
          'ritual_get_13QSSGRenderRay18IntersectionResult15sceneFaceNormal',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @intersects.SET
    def _setIntersects(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSSGRenderRay::IntersectionResult::intersects'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('intersects', value, bool)
      #  writes the data member bool
      #      QSSGRenderRay::IntersectionResult::intersects
      self.uglySide.call(
          'ritual_set_13QSSGRenderRay18IntersectionResult10intersects',
          value,
      )

    @rayLengthSquared.SET
    def _setRayLengthSquared(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSSGRenderRay::IntersectionResult::rayLengthSquared'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rayLengthSquared', value, int, float)
      #  writes the data member float
      #      QSSGRenderRay::IntersectionResult::rayLengthSquared
      self.uglySide.call(
          'ritual_set_13QSSGRenderRay18IntersectionResult16rayLengthSquared',
          value,
      )

    @relXY.SET
    def _setRelXY(self, value: QVector2D) -> None:
      """
      Writes Qt's data member 'QVector2D
      QSSGRenderRay::IntersectionResult::relXY'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector2D
      if not isinstance(value, QVector2D):
        raise TypeException('relXY', value, QVector2D)
      #  writes the data member QVector2D
      #      QSSGRenderRay::IntersectionResult::relXY
      self.uglySide.call(
          'ritual_set_13QSSGRenderRay18IntersectionResult5relXY',
          self._valueOf(value),
      )

    @scenePosition.SET
    def _setScenePosition(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QSSGRenderRay::IntersectionResult::scenePosition'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('scenePosition', value, QVector3D)
      #  writes the data member QVector3D
      #      QSSGRenderRay::IntersectionResult::scenePosition
      self.uglySide.call(
          'ritual_set_13QSSGRenderRay18IntersectionResult13scenePosition',
          self._valueOf(value),
      )

    @localPosition.SET
    def _setLocalPosition(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QSSGRenderRay::IntersectionResult::localPosition'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('localPosition', value, QVector3D)
      #  writes the data member QVector3D
      #      QSSGRenderRay::IntersectionResult::localPosition
      self.uglySide.call(
          'ritual_set_13QSSGRenderRay18IntersectionResult13localPosition',
          self._valueOf(value),
      )

    @faceNormal.SET
    def _setFaceNormal(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QSSGRenderRay::IntersectionResult::faceNormal'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('faceNormal', value, QVector3D)
      #  writes the data member QVector3D
      #      QSSGRenderRay::IntersectionResult::faceNormal
      self.uglySide.call(
          'ritual_set_13QSSGRenderRay18IntersectionResult10faceNormal',
          self._valueOf(value),
      )

    @sceneFaceNormal.SET
    def _setSceneFaceNormal(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QSSGRenderRay::IntersectionResult::sceneFaceNormal'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('sceneFaceNormal', value, QVector3D)
      #  writes the data member QVector3D
      #      QSSGRenderRay::IntersectionResult::sceneFaceNormal
      self.uglySide.call(
          'ritual_set_13QSSGRenderRay18IntersectionResult15sceneFaceNormal',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> IntersectionResult:
      """
      Gives a new QSSGRenderRay::IntersectionResult made by Qt's copy
      constructor: a C++ QSSGRenderRay::IntersectionResult of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGRenderRay.IntersectionResult(self)

    def __deepcopy__(self, memo: dict) -> IntersectionResult:
      """As '__copy__': C++ copies a QSSGRenderRay::IntersectionResult whole."""
      return QSSGRenderRay.IntersectionResult(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderRay::IntersectionResult::IntersectionResult()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderray-intersectionresult.html
      """
      #  QSSGRenderRay::IntersectionResult::IntersectionResult()
      self._noteCreation(
          QSSGRenderRay.IntersectionResult, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN13QSSGRenderRay18IntersectionResultC1Ev',
          ))

    @overload(float, QVector2D, QVector3D, QVector3D, QVector3D, QVector3D)
    def __init__(
        self,
        rl: float,
        relxy: QVector2D,
        scenePosition: QVector3D,
        localPosition: QVector3D,
        normal: QVector3D,
        sceneNormal: QVector3D,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderRay::IntersectionResult::IntersectionResult(float rl, const
      QVector2D &relxy, const QVector3D &scenePosition, const QVector3D
      &localPosition, const QVector3D &normal, const QVector3D
      &sceneNormal)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderray-intersectionresult.html

      Parameters
      ----------

      rl : float
        Passed on as it is.

      relxy : QVector2D
        Passed on as a value: Qt reads the C++ QVector2D, which stays
        Python's own.

      scenePosition : QVector3D
        Passed on as a value: Qt reads the C++ QVector3D, which stays
        Python's own.

      localPosition : QVector3D
        Passed on as a value: Qt reads the C++ QVector3D, which stays
        Python's own.

      normal : QVector3D
        Passed on as a value: Qt reads the C++ QVector3D, which stays
        Python's own.

      sceneNormal : QVector3D
        Passed on as a value: Qt reads the C++ QVector3D, which stays
        Python's own.
      """
      #  QSSGRenderRay::IntersectionResult::IntersectionResult(float rl,
      #      const QVector2D &relxy, const QVector3D &scenePosition, const
      #      QVector3D &localPosition, const QVector3D &normal, const
      #      QVector3D &sceneNormal)
      self._noteCreation(
          QSSGRenderRay.IntersectionResult, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN13QSSGRenderRay18IntersectionResultC1EfRK9QVector2D'
              'RK9QVector3DS6_S6_S6_',
              rl, self._valueOf(relxy), self._valueOf(scenePosition),
              self._valueOf(localPosition), self._valueOf(normal),
              self._valueOf(sceneNormal),
          ))

    @overload(THIS)
    def __init__(self, other: QSSGRenderRay.IntersectionResult) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderRay::IntersectionResult::IntersectionResult(const
      QSSGRenderRay::IntersectionResult &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderray-intersectionresult.html

      Parameters
      ----------

      other : QSSGRenderRay.IntersectionResult
        Passed on as a value: Qt reads the C++
        QSSGRenderRay::IntersectionResult, which stays Python's own.
      """
      #  QSSGRenderRay::IntersectionResult::IntersectionResult(const
      #      QSSGRenderRay::IntersectionResult &other)
      self._noteCreation(
          QSSGRenderRay.IntersectionResult, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN13QSSGRenderRay18IntersectionResultC1ERKS0_',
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

  #  Qt's 'QList<QSSGRenderRay::IntersectionResult>': the list of
  #  QSSGRenderRay::IntersectionResult, which 'QList[IntersectionResult]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QSSGRenderRay::IntersectionResult.
  QList.createSpecialization(
      IntersectionResult, 'value',
      make='ritual_list_make_QSSGRenderRay__IntersectionResult',
      add='ritual_list_add_QSSGRenderRay__IntersectionResult',
      size='ritual_list_size_QSSGRenderRay__IntersectionResult',
      at='ritual_list_at_QSSGRenderRay__IntersectionResult',
      drop='ritual_list_drop_QSSGRenderRay__IntersectionResult',
  )

  class RayData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderRay::RayData: a plain Python object
    standing in front of one C++ QSSGRenderRay::RayData.

    C++ hands a QSSGRenderRay::RayData around as a copy, so every C++
    QSSGRenderRay::RayData behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGRenderRay::RayData yet. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    QSSGRenderRay::RayData that Python can read are attributes, 5 in all:
    'globalTransform', 'ray', 'origin', 'directionInvers', 'direction'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderRay::RayData::~RayData()': the destructor: Python
      removes its C++ QSSGRenderRay::RayData by it, and has no other use for
      it.

    What has no ritual
    ------------------

    1 of the 3 functions Qt declares: 1 forbidden.

    What to expect
    --------------

    - The C++ QSSGRenderRay::RayData is created at the first use, not by
      'QSSGRenderRay::RayData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderRay::RayData back gives a copy the ritual
      made for Python, in a new cute QSSGRenderRay::RayData.
    """

    #  The enums Qt writes inside QSSGRenderRay::RayData, each a class in
    #  here as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class DirectionOp(CuteNum, scoped=True):
      """
      The enum 'QSSGRenderRay::RayData::DirectionOp' of Qt, with the 3 names
      Qt gives in it. C++ keeps these names inside the enum, so the class
      that holds the enum does not have them.
      """

      Normal = Kee[int](0)
      Swap = Kee[int](1)
      Zero = Kee[int](16)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderRay::RayData'

    #  Qt's '~QSSGRenderRay::RayData()'. Naming it makes this a value class:
    #  Python owns every C++ QSSGRenderRay::RayData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QSSGRenderRay7RayDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderRay::RayData, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    globalTransform = Field()
    ray = Field()
    origin = Field()
    directionInvers = Field()
    direction = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @globalTransform.GET
    def _getGlobalTransform(self) -> QMatrix4x4:
      """
      Reads Qt's data member 'const QMatrix4x4 &
      QSSGRenderRay::RayData::globalTransform'.
      """
      #  reads the data member const QMatrix4x4 &
      #      QSSGRenderRay::RayData::globalTransform
      address = self.uglySide.call(
          'ritual_get_13QSSGRenderRay7RayData15globalTransform',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteOwning(address)

    @ray.GET
    def _getRay(self) -> QSSGRenderRay:
      """
      Reads Qt's data member 'const QSSGRenderRay &
      QSSGRenderRay::RayData::ray'.
      """
      #  reads the data member const QSSGRenderRay &
      #      QSSGRenderRay::RayData::ray
      address = self.uglySide.call('ritual_get_13QSSGRenderRay7RayData3ray')
      return QSSGRenderRay._cuteOwning(address)

    @origin.GET
    def _getOrigin(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D QSSGRenderRay::RayData::origin'.
      """
      #  reads the data member const QVector3D QSSGRenderRay::RayData::origin
      address = self.uglySide.call(
          'ritual_get_13QSSGRenderRay7RayData6origin',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteOwning(address)

    @directionInvers.GET
    def _getDirectionInvers(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QSSGRenderRay::RayData::directionInvers'.
      """
      #  reads the data member const QVector3D
      #      QSSGRenderRay::RayData::directionInvers
      address = self.uglySide.call(
          'ritual_get_13QSSGRenderRay7RayData15directionInvers',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteOwning(address)

    @direction.GET
    def _getDirection(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D QSSGRenderRay::RayData::direction'.
      """
      #  reads the data member const QVector3D
      #      QSSGRenderRay::RayData::direction
      address = self.uglySide.call(
          'ritual_get_13QSSGRenderRay7RayData9direction',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RayData:
      """
      Gives a new QSSGRenderRay::RayData made by Qt's copy constructor: a C++
      QSSGRenderRay::RayData of its own, which Python owns, holding what this
      one holds.
      """
      return QSSGRenderRay.RayData(self)

    def __deepcopy__(self, memo: dict) -> RayData:
      """As '__copy__': C++ copies a QSSGRenderRay::RayData whole."""
      return QSSGRenderRay.RayData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QSSGRenderRay.RayData) -> None:
      """
      Notes what was given, for Qt's 'QSSGRenderRay::RayData::RayData(const
      QSSGRenderRay::RayData &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderray-raydata.html#RayData

      Parameters
      ----------

      other : QSSGRenderRay.RayData
        Passed on as a value: Qt reads the C++ QSSGRenderRay::RayData, which
        stays Python's own.
      """
      #  QSSGRenderRay::RayData::RayData(const QSSGRenderRay::RayData &other)
      self._noteCreation(QSSGRenderRay.RayData, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender',
          'ritual_ZN13QSSGRenderRay7RayDataC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGPlane, THIS)
  def intersect(
      inPlane: QSSGPlane,
      ray: QSSGRenderRay,
  ) -> Optional[QVector3D]:
    """
    Calls Qt's 'std::optional<QVector3D> QSSGRenderRay::intersect(const
    QSSGPlane &inPlane, const QSSGRenderRay &ray)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderray.html#intersect

    Parameters
    ----------

    inPlane : QSSGPlane
      Passed on as a value: Qt reads the C++ QSSGPlane, which stays Python's
      own.

    ray : QSSGRenderRay
      Passed on as a value: Qt reads the C++ QSSGRenderRay, which stays
      Python's own.

    Returns
    -------

    Optional[QVector3D]
      A new cute QVector3D around the copy Qt gave back. Python owns it. None
      where Qt gave back none.
    """
    #  std::optional<QVector3D> QSSGRenderRay::intersect(const QSSGPlane
    #      &inPlane, const QSSGRenderRay &ray)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN13QSSGRenderRay9intersectERK9QSSGPlaneRKS_',
        CuteMixin._valueOf(inPlane), CuteMixin._valueOf(ray),
    )
    if address is None:
      return None
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @staticmethod
  @overload(THIS, QVector3D, QVector3D, QVector3D, float, float, QVector3D)
  @overload(
      THIS, QVector3D, QVector3D, QVector3D, float, float, QVector3D,
      QSSGCullFaceMode,
  )
  def triangleIntersect(
      ray: QSSGRenderRay,
      v0: QVector3D,
      v1: QVector3D,
      v2: QVector3D,
      u: float,
      v: float,
      normal: QVector3D,
      cullMode: QSSGCullFaceMode = QSSGCullFaceMode.Back,
  ) -> Tuple[bool, float, float]:
    """
    Calls Qt's 'bool QSSGRenderRay::triangleIntersect(const QSSGRenderRay
    &ray, const QVector3D &v0, const QVector3D &v1, const QVector3D &v2,
    float &u, float &v, QVector3D &normal, QSSGCullFaceMode cullMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderray.html#triangleIntersect

    Parameters
    ----------

    ray : QSSGRenderRay
      Passed on as a value: Qt reads the C++ QSSGRenderRay, which stays
      Python's own.

    v0 : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    v1 : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    v2 : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    u : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    v : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    normal : QVector3D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    cullMode : QSSGCullFaceMode
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGCullFaceMode.Back.

    Returns
    -------

    Tuple[bool, float, float]
      What Qt gave back. Then what Qt left in 'u' and 'v'.
    """
    #  bool QSSGRenderRay::triangleIntersect(const QSSGRenderRay &ray, const
    #      QVector3D &v0, const QVector3D &v1, const QVector3D &v2, float &u,
    #      float &v, QVector3D &normal, QSSGCullFaceMode cullMode)
    u = ctypes.c_float(u)
    v = ctypes.c_float(v)
    given = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN13QSSGRenderRay17triangleIntersectERKS_RK9QVector3DS4_S4_'
        'RfS5_RS2_16QSSGCullFaceMode',
        CuteMixin._valueOf(ray), CuteMixin._valueOf(v0),
        CuteMixin._valueOf(v1), CuteMixin._valueOf(v2), ctypes.addressof(u),
        ctypes.addressof(v), CuteMixin._addressOf(normal), cullMode.value,
    )
    return given, u.value, v.value

  @staticmethod
  @overload(QMatrix4x4, THIS)
  def createRayData(
      globalTransform: QMatrix4x4,
      ray: QSSGRenderRay,
  ) -> RayData:
    """
    Calls Qt's 'RayData QSSGRenderRay::createRayData(const QMatrix4x4
    &globalTransform, const QSSGRenderRay &ray)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderray.html#createRayData

    Parameters
    ----------

    globalTransform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    ray : QSSGRenderRay
      Passed on as a value: Qt reads the C++ QSSGRenderRay, which stays
      Python's own.

    Returns
    -------

    RayData
      A new cute QSSGRenderRay::RayData around the copy Qt gave back. Python
      owns it.
    """
    #  RayData QSSGRenderRay::createRayData(const QMatrix4x4
    #      &globalTransform, const QSSGRenderRay &ray)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN13QSSGRenderRay13createRayDataERK10QMatrix4x4RKS_',
        CuteMixin._valueOf(globalTransform), CuteMixin._valueOf(ray),
    )
    return QSSGRenderRay.RayData._cuteOwning(address)

  @staticmethod
  @overload(RayData, HitResult)
  def createIntersectionResult(
      data: RayData,
      hit: HitResult,
  ) -> IntersectionResult:
    """
    Calls Qt's 'IntersectionResult
    QSSGRenderRay::createIntersectionResult(const RayData &data, const
    HitResult &hit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderray.html#createIntersectionResult

    Parameters
    ----------

    data : RayData
      Passed on as a value: Qt reads the C++ QSSGRenderRay::RayData, which
      stays Python's own.

    hit : HitResult
      Passed on as a value: Qt reads the C++ QSSGRenderRay::HitResult, which
      stays Python's own.

    Returns
    -------

    IntersectionResult
      A new cute QSSGRenderRay::IntersectionResult around the copy Qt gave
      back. Python owns it.
    """
    #  IntersectionResult QSSGRenderRay::createIntersectionResult(const
    #      RayData &data, const HitResult &hit)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN13QSSGRenderRay24createIntersectionResultERKNS_7RayDataER'
        'KNS_9HitResultE',
        CuteMixin._valueOf(data), CuteMixin._valueOf(hit),
    )
    return QSSGRenderRay.IntersectionResult._cuteOwning(address)

  @staticmethod
  @overload(RayData, QSSGBounds3)
  def intersectWithAABBv2(data: RayData, bounds: QSSGBounds3) -> HitResult:
    """
    Calls Qt's 'HitResult QSSGRenderRay::intersectWithAABBv2(const RayData
    &data, const QSSGBounds3 &bounds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderray.html#intersectWithAABBv2

    Parameters
    ----------

    data : RayData
      Passed on as a value: Qt reads the C++ QSSGRenderRay::RayData, which
      stays Python's own.

    bounds : QSSGBounds3
      Passed on as a value: Qt reads the C++ QSSGBounds3, which stays
      Python's own.

    Returns
    -------

    HitResult
      A new cute QSSGRenderRay::HitResult around the copy Qt gave back.
      Python owns it.
    """
    #  HitResult QSSGRenderRay::intersectWithAABBv2(const RayData &data,
    #      const QSSGBounds3 &bounds)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN13QSSGRenderRay19intersectWithAABBv2ERKNS_7RayDataERK11QS'
        'SGBounds3',
        CuteMixin._valueOf(data), CuteMixin._valueOf(bounds),
    )
    return QSSGRenderRay.HitResult._cuteOwning(address)

  @staticmethod
  @overload(
      RayData, QSSGMeshBVHNode, QSSGRenderMesh, QList[IntersectionResult],
  )
  @overload(RayData, QSSGMeshBVHNode, NoneType, QList[IntersectionResult])
  @overload(RayData, NoneType, QSSGRenderMesh, QList[IntersectionResult])
  @overload(RayData, NoneType, NoneType, QList[IntersectionResult])
  @overload(
      RayData, QSSGMeshBVHNode, QSSGRenderMesh, QList[IntersectionResult],
      QSSGCullFaceMode,
  )
  @overload(
      RayData, QSSGMeshBVHNode, NoneType, QList[IntersectionResult],
      QSSGCullFaceMode,
  )
  @overload(
      RayData, NoneType, QSSGRenderMesh, QList[IntersectionResult],
      QSSGCullFaceMode,
  )
  @overload(
      RayData, NoneType, NoneType, QList[IntersectionResult],
      QSSGCullFaceMode,
  )
  @overload(
      RayData, QSSGMeshBVHNode, QSSGRenderMesh, QList[IntersectionResult],
      QSSGCullFaceMode, int,
  )
  @overload(
      RayData, QSSGMeshBVHNode, NoneType, QList[IntersectionResult],
      QSSGCullFaceMode, int,
  )
  @overload(
      RayData, NoneType, QSSGRenderMesh, QList[IntersectionResult],
      QSSGCullFaceMode, int,
  )
  @overload(
      RayData, NoneType, NoneType, QList[IntersectionResult],
      QSSGCullFaceMode, int,
  )
  def intersectWithBVH(
      data: RayData,
      bvh: Optional[QSSGMeshBVHNode],
      mesh: Optional[QSSGRenderMesh],
      intersections: QList[IntersectionResult],
      cullMode: QSSGCullFaceMode = QSSGCullFaceMode.Back,
      depth: int = 0,
  ) -> QList[IntersectionResult]:
    """
    Calls Qt's 'void QSSGRenderRay::intersectWithBVH(const RayData &data,
    const QSSGMeshBVHNode *bvh, const QSSGRenderMesh *mesh,
    QVector<IntersectionResult> &intersections, QSSGCullFaceMode cullMode,
    int depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderray.html#intersectWithBVH

    Parameters
    ----------

    data : RayData
      Passed on as a value: Qt reads the C++ QSSGRenderRay::RayData, which
      stays Python's own.

    bvh : Optional[QSSGMeshBVHNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mesh : Optional[QSSGRenderMesh]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    intersections : QList[IntersectionResult]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    cullMode : QSSGCullFaceMode
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGCullFaceMode.Back.

    depth : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QList[IntersectionResult]
      What Qt left in 'intersections', in that order.
    """
    #  void QSSGRenderRay::intersectWithBVH(const RayData &data, const
    #      QSSGMeshBVHNode *bvh, const QSSGRenderMesh *mesh,
    #      QVector<IntersectionResult> &intersections, QSSGCullFaceMode
    #      cullMode, int depth)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN13QSSGRenderRay16intersectWithBVHERKNS_7RayDataEPK15QSSGM'
        'eshBVHNodePK14QSSGRenderMeshR5QListINS_18IntersectionResultEE16QSS'
        'GCullFaceModei',
        CuteMixin._valueOf(data), CuteMixin._addressOf(bvh),
        CuteMixin._addressOf(mesh), CuteMixin._valueOf(intersections),
        cullMode.value, depth,
    )
    return intersections

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderRay'

  #  Qt's '~QSSGRenderRay()'. Naming it makes this a value class: Python owns
  #  every C++ QSSGRenderRay behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGRenderRayD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderRay, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  origin = Field()
  direction = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @origin.GET
  def _getOrigin(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderRay::origin' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGRenderRay. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D QSSGRenderRay::origin
    address = self.uglySide.call('ritual_get_13QSSGRenderRay6origin')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @direction.GET
  def _getDirection(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderRay::direction' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRenderRay. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D QSSGRenderRay::direction
    address = self.uglySide.call('ritual_get_13QSSGRenderRay9direction')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @overload(QMatrix4x4, QSSGBounds3, QSSGRenderBasisPlanes)
  def relative(
      self,
      inGlobalTransform: QMatrix4x4,
      inBounds: QSSGBounds3,
      inPlane: QSSGRenderBasisPlanes,
  ) -> Optional[QVector2D]:
    """
    Calls Qt's 'std::optional<QVector2D> QSSGRenderRay::relative(const
    QMatrix4x4 &inGlobalTransform, const QSSGBounds3 &inBounds,
    QSSGRenderBasisPlanes inPlane) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderray.html#relative

    Parameters
    ----------

    inGlobalTransform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    inBounds : QSSGBounds3
      Passed on as a value: Qt reads the C++ QSSGBounds3, which stays
      Python's own.

    inPlane : QSSGRenderBasisPlanes
      Passed on as its number.

    Returns
    -------

    Optional[QVector2D]
      A new cute QVector2D around the copy Qt gave back. Python owns it. None
      where Qt gave back none.
    """
    #  std::optional<QVector2D> QSSGRenderRay::relative(const QMatrix4x4
    #      &inGlobalTransform, const QSSGBounds3 &inBounds,
    #      QSSGRenderBasisPlanes inPlane) const
    address = self.uglySide.call(
        'ritual_ZNK13QSSGRenderRay8relativeERK10QMatrix4x4RK11QSSGBounds321'
        'QSSGRenderBasisPlanes',
        self._valueOf(inGlobalTransform), self._valueOf(inBounds),
        inPlane.value,
    )
    if address is None:
      return None
    from ..QtGui import QVector2D
    return QVector2D._cuteOwning(address)

  @overload(QMatrix4x4, QSSGBounds3)
  def relativeXY(
      self,
      inGlobalTransform: QMatrix4x4,
      inBounds: QSSGBounds3,
  ) -> Optional[QVector2D]:
    """
    Calls Qt's 'std::optional<QVector2D> QSSGRenderRay::relativeXY(const
    QMatrix4x4 &inGlobalTransform, const QSSGBounds3 &inBounds) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderray.html#relativeXY

    Parameters
    ----------

    inGlobalTransform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    inBounds : QSSGBounds3
      Passed on as a value: Qt reads the C++ QSSGBounds3, which stays
      Python's own.

    Returns
    -------

    Optional[QVector2D]
      A new cute QVector2D around the copy Qt gave back. Python owns it. None
      where Qt gave back none.
    """
    #  std::optional<QVector2D> QSSGRenderRay::relativeXY(const QMatrix4x4
    #      &inGlobalTransform, const QSSGBounds3 &inBounds) const
    address = self.uglySide.call(
        'ritual_ZNK13QSSGRenderRay10relativeXYERK10QMatrix4x4RK11QSSGBounds'
        '3',
        self._valueOf(inGlobalTransform), self._valueOf(inBounds),
    )
    if address is None:
      return None
    from ..QtGui import QVector2D
    return QVector2D._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @origin.SET
  def _setOrigin(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderRay::origin'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('origin', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderRay::origin
    self.uglySide.call(
        'ritual_set_13QSSGRenderRay6origin', self._valueOf(value),
    )

  @direction.SET
  def _setDirection(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderRay::direction'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('direction', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderRay::direction
    self.uglySide.call(
        'ritual_set_13QSSGRenderRay9direction', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRenderRay:
    """
    Gives a new QSSGRenderRay made by Qt's copy constructor: a C++
    QSSGRenderRay of its own, which Python owns, holding what this one holds.
    """
    return QSSGRenderRay(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderRay:
    """As '__copy__': C++ copies a QSSGRenderRay whole."""
    return QSSGRenderRay(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGRenderRay::QSSGRenderRay()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderray.html#QSSGRenderRay
    """
    #  QSSGRenderRay::QSSGRenderRay()
    self._noteCreation(QSSGRenderRay, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN13QSSGRenderRayC1Ev',
    ))

  @overload(QVector3D, QVector3D)
  def __init__(self, inOrigin: QVector3D, inDirection: QVector3D) -> None:
    """
    Notes what was given, for Qt's 'QSSGRenderRay::QSSGRenderRay(const
    QVector3D &inOrigin, const QVector3D &inDirection)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderray.html#QSSGRenderRay

    Parameters
    ----------

    inOrigin : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    inDirection : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  QSSGRenderRay::QSSGRenderRay(const QVector3D &inOrigin, const
    #      QVector3D &inDirection)
    self._noteCreation(QSSGRenderRay, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN13QSSGRenderRayC1ERK9QVector3DS2_',
        self._valueOf(inOrigin), self._valueOf(inDirection),
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRenderRay) -> None:
    """
    Notes what was given, for Qt's 'QSSGRenderRay::QSSGRenderRay(const
    QSSGRenderRay &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderray.html#QSSGRenderRay

    Parameters
    ----------

    other : QSSGRenderRay
      Passed on as a value: Qt reads the C++ QSSGRenderRay, which stays
      Python's own.
    """
    #  QSSGRenderRay::QSSGRenderRay(const QSSGRenderRay &other)
    self._noteCreation(QSSGRenderRay, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN13QSSGRenderRayC1ERKS_',
        self._valueOf(other),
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

  @staticmethod
  def intersectWithBVHTriangles(*__, **_) -> Never:
    """
    Qt's 'QVector<IntersectionResult>
    QSSGRenderRay::intersectWithBVHTriangles(const RayData &data, const
    std::vector<QSSGMeshBVHTriangle> &bvhTriangles, int triangleOffset, int
    triangleCount, QSSGCullFaceMode cullMode)': names
    'std::vector<QSSGMeshBVHTriangle>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRenderRay.intersectWithBVHTriangles' has no cute function "
        "yet. Qt's 'QVector<IntersectionResult> "
        "QSSGRenderRay::intersectWithBVHTriangles(const RayData &data, "
        "const std::vector<QSSGMeshBVHTriangle> &bvhTriangles, int "
        "triangleOffset, int triangleCount, QSSGCullFaceMode cullMode)': "
        "names 'std::vector<QSSGMeshBVHTriangle>', which has no cute class "
        "yet.")
