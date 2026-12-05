"""
QSSGRenderPickResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderpickresult.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderPickResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderPickResult: a plain Python object standing
  in front of one C++ QSSGRenderPickResult.

  C++ hands a QSSGRenderPickResult around as a copy, so every C++
  QSSGRenderPickResult behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRenderPickResult yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSSGRenderPickResult
  that Python can read are attributes, 9 in all: 'm_hitObject',
  'm_distanceSq', 'm_localUVCoords', 'm_scenePosition', 'm_localPosition',
  'm_faceNormal', 'm_sceneNormal', 'm_subset', 'm_instanceIndex'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderPickResult::~QSSGRenderPickResult()': the destructor:
    Python removes its C++ QSSGRenderPickResult by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGRenderPickResult is created at the first use, not by
    'QSSGRenderPickResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderPickResult back gives a copy the ritual
    made for Python, in a new cute QSSGRenderPickResult.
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

  #  Qt's '~QSSGRenderPickResult()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRenderPickResult behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QSSGRenderPickResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderPickResult, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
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
  def _getM_hitObject(self) -> Optional[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'const QSSGRenderGraphObject *
    QSSGRenderPickResult::m_hitObject'.
    """
    #  reads the data member const QSSGRenderGraphObject *
    #      QSSGRenderPickResult::m_hitObject
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderPickResult11m_hitObject',
    )
    from . import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

  @m_distanceSq.GET
  def _getM_distanceSq(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderPickResult::m_distanceSq'.
    """
    #  reads the data member float QSSGRenderPickResult::m_distanceSq
    return self.uglySide.call(
        'ritual_get_20QSSGRenderPickResult12m_distanceSq',
    )

  @m_localUVCoords.GET
  def _getM_localUVCoords(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QSSGRenderPickResult::m_localUVCoords'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderPickResult. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector2D QSSGRenderPickResult::m_localUVCoords
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderPickResult15m_localUVCoords',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @m_scenePosition.GET
  def _getM_scenePosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderPickResult::m_scenePosition'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderPickResult. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QSSGRenderPickResult::m_scenePosition
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderPickResult15m_scenePosition',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_localPosition.GET
  def _getM_localPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderPickResult::m_localPosition'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderPickResult. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QSSGRenderPickResult::m_localPosition
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderPickResult15m_localPosition',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_faceNormal.GET
  def _getM_faceNormal(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderPickResult::m_faceNormal' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderPickResult. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QSSGRenderPickResult::m_faceNormal
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderPickResult12m_faceNormal',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_sceneNormal.GET
  def _getM_sceneNormal(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderPickResult::m_sceneNormal' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderPickResult. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QSSGRenderPickResult::m_sceneNormal
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderPickResult13m_sceneNormal',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_subset.GET
  def _getM_subset(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderPickResult::m_subset'.
    """
    #  reads the data member int QSSGRenderPickResult::m_subset
    return self.uglySide.call('ritual_get_20QSSGRenderPickResult8m_subset')

  @m_instanceIndex.GET
  def _getM_instanceIndex(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderPickResult::m_instanceIndex'.
    """
    #  reads the data member int QSSGRenderPickResult::m_instanceIndex
    return self.uglySide.call(
        'ritual_get_20QSSGRenderPickResult15m_instanceIndex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_hitObject.SET
  def _setM_hitObject(self, value: QSSGRenderGraphObject) -> None:
    """
    Writes Qt's data member 'const QSSGRenderGraphObject *
    QSSGRenderPickResult::m_hitObject'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderGraphObject
    if not isinstance(value, (QSSGRenderGraphObject, NoneType)):
      raise TypeException(
          'm_hitObject', value, QSSGRenderGraphObject, NoneType)
    #  writes the data member const QSSGRenderGraphObject *
    #      QSSGRenderPickResult::m_hitObject
    self.uglySide.call(
        'ritual_set_20QSSGRenderPickResult11m_hitObject',
        self._addressOf(value),
    )

  @m_distanceSq.SET
  def _setM_distanceSq(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderPickResult::m_distanceSq'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_distanceSq', value, int, float)
    #  writes the data member float QSSGRenderPickResult::m_distanceSq
    self.uglySide.call(
        'ritual_set_20QSSGRenderPickResult12m_distanceSq', value,
    )

  @m_localUVCoords.SET
  def _setM_localUVCoords(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D
    QSSGRenderPickResult::m_localUVCoords'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_localUVCoords', value, QVector2D)
    #  writes the data member QVector2D QSSGRenderPickResult::m_localUVCoords
    self.uglySide.call(
        'ritual_set_20QSSGRenderPickResult15m_localUVCoords',
        self._valueOf(value),
    )

  @m_scenePosition.SET
  def _setM_scenePosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QSSGRenderPickResult::m_scenePosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_scenePosition', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderPickResult::m_scenePosition
    self.uglySide.call(
        'ritual_set_20QSSGRenderPickResult15m_scenePosition',
        self._valueOf(value),
    )

  @m_localPosition.SET
  def _setM_localPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QSSGRenderPickResult::m_localPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_localPosition', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderPickResult::m_localPosition
    self.uglySide.call(
        'ritual_set_20QSSGRenderPickResult15m_localPosition',
        self._valueOf(value),
    )

  @m_faceNormal.SET
  def _setM_faceNormal(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderPickResult::m_faceNormal'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_faceNormal', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderPickResult::m_faceNormal
    self.uglySide.call(
        'ritual_set_20QSSGRenderPickResult12m_faceNormal',
        self._valueOf(value),
    )

  @m_sceneNormal.SET
  def _setM_sceneNormal(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderPickResult::m_sceneNormal'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_sceneNormal', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderPickResult::m_sceneNormal
    self.uglySide.call(
        'ritual_set_20QSSGRenderPickResult13m_sceneNormal',
        self._valueOf(value),
    )

  @m_subset.SET
  def _setM_subset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderPickResult::m_subset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_subset', value, int)
    #  writes the data member int QSSGRenderPickResult::m_subset
    self.uglySide.call('ritual_set_20QSSGRenderPickResult8m_subset', value)

  @m_instanceIndex.SET
  def _setM_instanceIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderPickResult::m_instanceIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_instanceIndex', value, int)
    #  writes the data member int QSSGRenderPickResult::m_instanceIndex
    self.uglySide.call(
        'ritual_set_20QSSGRenderPickResult15m_instanceIndex', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRenderPickResult:
    """
    Gives a new QSSGRenderPickResult made by Qt's copy constructor: a C++
    QSSGRenderPickResult of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGRenderPickResult(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderPickResult:
    """As '__copy__': C++ copies a QSSGRenderPickResult whole."""
    return QSSGRenderPickResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderPickResult::QSSGRenderPickResult()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderpickresult.html#QSSGRenderPickResult
    """
    #  QSSGRenderPickResult::QSSGRenderPickResult()
    self._noteCreation(QSSGRenderPickResult, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN20QSSGRenderPickResultC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRenderPickResult) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderPickResult::QSSGRenderPickResult(const QSSGRenderPickResult
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderpickresult.html#QSSGRenderPickResult

    Parameters
    ----------

    other : QSSGRenderPickResult
      Passed on as a value: Qt reads the C++ QSSGRenderPickResult, which
      stays Python's own.
    """
    #  QSSGRenderPickResult::QSSGRenderPickResult(const QSSGRenderPickResult
    #      &other)
    self._noteCreation(QSSGRenderPickResult, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN20QSSGRenderPickResultC1ERKS_',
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
