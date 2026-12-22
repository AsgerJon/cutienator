"""
QSSGRenderPickResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGRenderPickResult in
#  'ssg/qssgrenderpickresult.h', a folder of headers ClassGenerator writes no
#  class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtGui import QVector2D, QVector3D
from . import QSSGRenderGraphObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QSSGRenderPickResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderPickResult: what a ray into a scene of Qt
  Quick 3D hit, and where. No function Qt declares for a program takes one or
  gives one: 'View3D.pick' of QML gives a 'PickResult' in its place.

  A program makes one, as in C++. C++ copies one whole, so every C++ object
  behind a cute one is Python's own.

  What exists
  -----------

  Every data member Qt declares, 9 attributes: 'm_hitObject', 'm_distanceSq',
  'm_localUVCoords', 'm_scenePosition', 'm_localPosition', 'm_faceNormal',
  'm_sceneNormal', 'm_subset' and 'm_instanceIndex'. It can be made from
  Python, in 2 ways; see '__init__'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderPickResult'

  #  The destructor the compiler writes for the struct. Naming it makes this
  #  a value class: Python owns every C++ object behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_pick_result_drop'

  #  Fallback Variables

  #  Private Variables
  #  The cute object 'm_hitObject' stands for: only a program writes it.
  __hit_object__ = None

  #  Public Variables
  m_hitObject = Field()
  m_distanceSq = Field()
  m_localUVCoords = Field()
  m_scenePosition = Field()
  m_localPosition = Field()
  m_faceNormal = Field()
  m_sceneNormal = Field()
  m_subset = Field()
  m_instanceIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_hitObject.GET
  def _getHitObject(self) -> Optional[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'const QSSGRenderGraphObject
    *QSSGRenderPickResult::m_hitObject': what was hit, None for nothing.
    """
    #  reads the data member const QSSGRenderGraphObject
    #      *QSSGRenderPickResult::m_hitObject
    if self.uglySide.call('ritual_cute_pick_result_hit_object') is None:
      return None
    return self.__hit_object__

  @m_distanceSq.GET
  def _getDistanceSq(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderPickResult::m_distanceSq': how
    far away it was hit, squared.
    """
    #  reads the data member float QSSGRenderPickResult::m_distanceSq
    return self.uglySide.call(
        'ritual_cute_pick_result_distance')

  @m_localUVCoords.GET
  def _getLocalUVCoords(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QSSGRenderPickResult::m_localUVCoords':
    where on its texture it was hit, read in place: a change made through it
    changes this result.
    """
    #  reads the data member QVector2D QSSGRenderPickResult::m_localUVCoords
    return QVector2D._cuteInside(self.uglySide.call(
        'ritual_cute_pick_result_coords'), self)

  @m_scenePosition.GET
  def _getScenePosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderPickResult::m_scenePosition':
    where in the scene it was hit, read in place: a change made through it
    changes this result.
    """
    #  reads the data member QVector3D QSSGRenderPickResult::m_scenePosition
    return QVector3D._cuteInside(self.uglySide.call(
        'ritual_cute_pick_result_vector', 0), self)

  @m_localPosition.GET
  def _getLocalPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderPickResult::m_localPosition':
    where on the object it was hit, read in place: a change made through it
    changes this result.
    """
    #  reads the data member QVector3D QSSGRenderPickResult::m_localPosition
    return QVector3D._cuteInside(self.uglySide.call(
        'ritual_cute_pick_result_vector', 1), self)

  @m_faceNormal.GET
  def _getFaceNormal(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderPickResult::m_faceNormal':
    which way the surface faces, on the object, read in place: a change made
    through it changes this result.
    """
    #  reads the data member QVector3D QSSGRenderPickResult::m_faceNormal
    return QVector3D._cuteInside(self.uglySide.call(
        'ritual_cute_pick_result_vector', 2), self)

  @m_sceneNormal.GET
  def _getSceneNormal(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderPickResult::m_sceneNormal':
    which way the surface faces, in the scene, read in place: a change made
    through it changes this result.
    """
    #  reads the data member QVector3D QSSGRenderPickResult::m_sceneNormal
    return QVector3D._cuteInside(self.uglySide.call(
        'ritual_cute_pick_result_vector', 3), self)

  @m_subset.GET
  def _getSubset(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderPickResult::m_subset': which part
    of the model it was.
    """
    #  reads the data member int QSSGRenderPickResult::m_subset
    return self.uglySide.call(
        'ritual_cute_pick_result_index', 0)

  @m_instanceIndex.GET
  def _getInstanceIndex(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderPickResult::m_instanceIndex': which
    of its copies it was, -1 for none.
    """
    #  reads the data member int QSSGRenderPickResult::m_instanceIndex
    return self.uglySide.call(
        'ritual_cute_pick_result_index', 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_hitObject.SET
  def _setHitObject(self, value: Optional[QSSGRenderGraphObject]) -> None:
    """
    Writes Qt's data member 'const QSSGRenderGraphObject
    *QSSGRenderPickResult::m_hitObject'. The object is kept for as long as
    this result is there, and is what 'm_hitObject' gives.
    """
    if value is not None and not isinstance(value, QSSGRenderGraphObject):
      raise TypeException(
          'm_hitObject', value, QSSGRenderGraphObject, type(None))
    #  writes the data member const QSSGRenderGraphObject
    #      *QSSGRenderPickResult::m_hitObject
    self.uglySide.call(
        'ritual_cute_pick_result_set_hit_object',
        None if value is None else self._valueOf(value))
    self.__hit_object__ = value

  @m_distanceSq.SET
  def _setDistanceSq(self, value: float) -> None:
    """Writes Qt's data member 'float QSSGRenderPickResult::m_distanceSq'."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
      raise TypeException('m_distanceSq', value, float)
    #  writes the data member float QSSGRenderPickResult::m_distanceSq
    self.uglySide.call(
        'ritual_cute_pick_result_set_distance', float(value))

  @m_localUVCoords.SET
  def _setLocalUVCoords(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D
    QSSGRenderPickResult::m_localUVCoords'.
    """
    if not isinstance(value, QVector2D):
      raise TypeException('m_localUVCoords', value, QVector2D)
    #  writes the data member QVector2D QSSGRenderPickResult::m_localUVCoords
    self.uglySide.call(
        'ritual_cute_pick_result_set_coords', self._valueOf(value))

  @m_scenePosition.SET
  def _setScenePosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QSSGRenderPickResult::m_scenePosition'.
    """
    if not isinstance(value, QVector3D):
      raise TypeException('m_scenePosition', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderPickResult::m_scenePosition
    place = self.uglySide.call('ritual_cute_pick_result_vector', 0)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_cute_pick_result_set_vector',
        place, self._valueOf(value))

  @m_localPosition.SET
  def _setLocalPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QSSGRenderPickResult::m_localPosition'.
    """
    if not isinstance(value, QVector3D):
      raise TypeException('m_localPosition', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderPickResult::m_localPosition
    place = self.uglySide.call('ritual_cute_pick_result_vector', 1)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_cute_pick_result_set_vector',
        place, self._valueOf(value))

  @m_faceNormal.SET
  def _setFaceNormal(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderPickResult::m_faceNormal'.
    """
    if not isinstance(value, QVector3D):
      raise TypeException('m_faceNormal', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderPickResult::m_faceNormal
    place = self.uglySide.call('ritual_cute_pick_result_vector', 2)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_cute_pick_result_set_vector',
        place, self._valueOf(value))

  @m_sceneNormal.SET
  def _setSceneNormal(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderPickResult::m_sceneNormal'.
    """
    if not isinstance(value, QVector3D):
      raise TypeException('m_sceneNormal', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderPickResult::m_sceneNormal
    place = self.uglySide.call('ritual_cute_pick_result_vector', 3)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_cute_pick_result_set_vector',
        place, self._valueOf(value))

  @m_subset.SET
  def _setSubset(self, value: int) -> None:
    """Writes Qt's data member 'int QSSGRenderPickResult::m_subset'."""
    if isinstance(value, bool) or not isinstance(value, int):
      raise TypeException('m_subset', value, int)
    #  writes the data member int QSSGRenderPickResult::m_subset
    self.uglySide.call(
        'ritual_cute_pick_result_set_index', 0, value)

  @m_instanceIndex.SET
  def _setInstanceIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderPickResult::m_instanceIndex'.
    """
    if isinstance(value, bool) or not isinstance(value, int):
      raise TypeException('m_instanceIndex', value, int)
    #  writes the data member int QSSGRenderPickResult::m_instanceIndex
    self.uglySide.call(
        'ritual_cute_pick_result_set_index', 1, value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRenderPickResult:
    """Gives a new one made by C++'s copy constructor, holding what this one
    holds."""
    return QSSGRenderPickResult(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderPickResult:
    """As '__copy__': C++ copies it whole."""
    return QSSGRenderPickResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """Notes the making of one as Qt begins it, which C++ makes at the
    first use."""
    #  QSSGRenderPickResult::QSSGRenderPickResult()
    self._noteCreation(QSSGRenderPickResult, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_pick_result_make'))

  @overload(THIS)
  def __init__(self, other: QSSGRenderPickResult) -> None:
    """Makes a copy of what another one holds now."""
    #  QSSGRenderPickResult::QSSGRenderPickResult(const
    #      QSSGRenderPickResult &other)
    self._noteCreation(QSSGRenderPickResult, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_pick_result_copy', self._valueOf(other)))
    self._getUglySide()
    self.__hit_object__ = other.__hit_object__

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
