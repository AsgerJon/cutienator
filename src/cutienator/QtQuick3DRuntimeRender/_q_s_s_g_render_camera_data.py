"""
QSSGRenderCameraData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderCameraData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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


class QSSGRenderCameraData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderCameraData: a plain Python object standing
  in front of one C++ QSSGRenderCameraData.

  C++ hands a QSSGRenderCameraData around as a copy, so every C++
  QSSGRenderCameraData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRenderCameraData yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSSGRenderCameraData
  that Python can read are attributes, 4 in all: 'viewProjection',
  'clippingFrustum', 'direction', 'position'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderCameraData::~QSSGRenderCameraData()': the destructor:
    Python removes its C++ QSSGRenderCameraData by it, and has no other use
    for it.
  - Qt's 'writes the data member std::optional<QSSGClippingFrustum>
    QSSGRenderCameraData::clippingFrustum': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSSGRenderCameraData is created at the first use, not by
    'QSSGRenderCameraData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderCameraData back gives a copy the ritual
    made for Python, in a new cute QSSGRenderCameraData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderCameraData'

  #  Qt's '~QSSGRenderCameraData()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRenderCameraData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QSSGRenderCameraDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderCameraData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  viewProjection = Field()
  clippingFrustum = Field()
  direction = Field()
  position = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @viewProjection.GET
  def _getViewProjection(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QSSGRenderCameraData::viewProjection'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderCameraData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMatrix4x4 QSSGRenderCameraData::viewProjection
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderCameraData14viewProjection',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @clippingFrustum.GET
  def _getClippingFrustum(self) -> Optional[QSSGClippingFrustum]:
    """
    Reads Qt's data member 'std::optional<QSSGClippingFrustum>
    QSSGRenderCameraData::clippingFrustum'.
    """
    #  reads the data member std::optional<QSSGClippingFrustum>
    #      QSSGRenderCameraData::clippingFrustum
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderCameraData15clippingFrustum',
    )
    if address is None:
      return None
    from . import QSSGClippingFrustum
    return QSSGClippingFrustum._cuteOwning(address)

  @direction.GET
  def _getDirection(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderCameraData::direction' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderCameraData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QSSGRenderCameraData::direction
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderCameraData9direction',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @position.GET
  def _getPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderCameraData::position' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderCameraData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QSSGRenderCameraData::position
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderCameraData8position',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @viewProjection.SET
  def _setViewProjection(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    QSSGRenderCameraData::viewProjection'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('viewProjection', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 QSSGRenderCameraData::viewProjection
    self.uglySide.call(
        'ritual_set_20QSSGRenderCameraData14viewProjection',
        self._valueOf(value),
    )

  @direction.SET
  def _setDirection(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderCameraData::direction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('direction', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderCameraData::direction
    self.uglySide.call(
        'ritual_set_20QSSGRenderCameraData9direction', self._valueOf(value),
    )

  @position.SET
  def _setPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderCameraData::position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('position', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderCameraData::position
    self.uglySide.call(
        'ritual_set_20QSSGRenderCameraData8position', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRenderCameraData:
    """
    Gives a new QSSGRenderCameraData made by Qt's copy constructor: a C++
    QSSGRenderCameraData of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGRenderCameraData(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderCameraData:
    """As '__copy__': C++ copies a QSSGRenderCameraData whole."""
    return QSSGRenderCameraData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderCameraData::QSSGRenderCameraData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercameradata.html#QSSGRenderCameraData
    """
    #  QSSGRenderCameraData::QSSGRenderCameraData()
    self._noteCreation(QSSGRenderCameraData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN20QSSGRenderCameraDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRenderCameraData) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderCameraData::QSSGRenderCameraData(const QSSGRenderCameraData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercameradata.html#QSSGRenderCameraData

    Parameters
    ----------

    other : QSSGRenderCameraData
      Passed on as a value: Qt reads the C++ QSSGRenderCameraData, which
      stays Python's own.
    """
    #  QSSGRenderCameraData::QSSGRenderCameraData(const QSSGRenderCameraData
    #      &other)
    self._noteCreation(QSSGRenderCameraData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN20QSSGRenderCameraDataC1ERKS_',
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
