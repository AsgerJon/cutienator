"""
QQuickPathPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpath_p_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickPathPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate, QStringList
from . import QQuickPath

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickPathElement
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickPathElement = WAIT['QQuickPathElement']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPathPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickPathPrivate: a plain Python object standing in
  front of one C++ QQuickPathPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQuickPathPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPathPrivate that has a ritual and that Python
  can call so far, 8 names in all: 'q_func', 'get', 'appendPathElement',
  'removeLastPathElement', 'replacePathElement', 'clearPathElements',
  'enablePathElement', 'disablePathElement'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQuickPathPrivate that Python
  can read are attributes, 17 in all: '_path', '_pathElements',
  '_pointCache', '_attributePoints', '_attributes', '_pathCurves',
  '_pathTexts', 'prevBez', 'pathLength', 'scale', 'closed',
  'componentComplete', 'isShapePath', 'simplify', 'processPending',
  'asynchronous', 'useCustomPath'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickPath *QQuickPathPrivate::q_func() const': takes in
    Python what 'QQuickPath *QQuickPathPrivate::q_func()' takes.
  - Qt's 'const QQuickPathPrivate *QQuickPathPrivate::get(const QQuickPath
    *path)': takes in Python what 'QQuickPathPrivate
    *QQuickPathPrivate::get(QQuickPath *path)' takes.

  What to expect
  --------------

  - The C++ QQuickPathPrivate is created at the first use, not by
    'QQuickPathPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPathPrivate.
  """

  #  The enums Qt writes inside QQuickPathPrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DeleteElementPolicy(CuteNum, scoped=True):
    """
    The enum 'QQuickPathPrivate::DeleteElementPolicy' of Qt, with the 2 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    DontDelete = Kee[int](0)
    Delete = Kee[int](1)

  class ProcessPathPolicy(CuteNum, scoped=True):
    """
    The enum 'QQuickPathPrivate::ProcessPathPolicy' of Qt, with the 2 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    DontProcess = Kee[int](0)
    Process = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickPath)
  @overload(NoneType)
  def get(path: Optional[QQuickPath]) -> Optional[QQuickPathPrivate]:
    """
    Calls Qt's 'QQuickPathPrivate *QQuickPathPrivate::get(QQuickPath *path)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathprivate.html#get

    Parameters
    ----------

    path : Optional[QQuickPath]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickPathPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPathPrivate *QQuickPathPrivate::get(QQuickPath *path)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickPathPrivate3getEP10QQuickPath',
        CuteMixin._addressOf(path),
    )
    return QQuickPathPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPathPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPathPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  _path = Field()
  _pathElements = Field()
  _pointCache = Field()
  _attributePoints = Field()
  _attributes = Field()
  _pathCurves = Field()
  _pathTexts = Field()
  prevBez = Field()
  pathLength = Field()
  scale = Field()
  closed = Field()
  componentComplete = Field()
  isShapePath = Field()
  simplify = Field()
  processPending = Field()
  asynchronous = Field()
  useCustomPath = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_path.GET
  def _getPath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath QQuickPathPrivate::_path' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickPathPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPainterPath QQuickPathPrivate::_path
    address = self.uglySide.call('ritual_get_17QQuickPathPrivate5_path')
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @_pathElements.GET
  def _getPathElements(self) -> QList[QQuickPathElement]:
    """
    Reads Qt's data member 'QList<QQuickPathElement *>
    QQuickPathPrivate::_pathElements' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickPathPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickPathElement *>
    #      QQuickPathPrivate::_pathElements
    address = self.uglySide.call(
        'ritual_get_17QQuickPathPrivate13_pathElements',
    )
    from . import QQuickPathElement
    return QList[QQuickPathElement]._cuteInside(address, self)

  @_pointCache.GET
  def _getPointCache(self) -> QList[QPointF]:
    """
    Reads Qt's data member 'QList<QPointF> QQuickPathPrivate::_pointCache' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPathPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QPointF> QQuickPathPrivate::_pointCache
    address = self.uglySide.call(
        'ritual_get_17QQuickPathPrivate11_pointCache',
    )
    from ..QtCore import QPointF
    return QList[QPointF]._cuteInside(address, self)

  @_attributePoints.GET
  def _getAttributePoints(self) -> QList[QQuickPath.AttributePoint]:
    """
    Reads Qt's data member 'QList<QQuickPath::AttributePoint>
    QQuickPathPrivate::_attributePoints' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickPathPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickPath::AttributePoint>
    #      QQuickPathPrivate::_attributePoints
    address = self.uglySide.call(
        'ritual_get_17QQuickPathPrivate16_attributePoints',
    )
    return QList[QQuickPath.AttributePoint]._cuteInside(address, self)

  @_attributes.GET
  def _getAttributes(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQuickPathPrivate::_attributes' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPathPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QQuickPathPrivate::_attributes
    address = self.uglySide.call(
        'ritual_get_17QQuickPathPrivate11_attributes',
    )
    return QStringList._cuteInside(address, self)

  @_pathCurves.GET
  def _getPathCurves(self) -> QList[QQuickCurve]:
    """
    Reads Qt's data member 'QList<QQuickCurve *>
    QQuickPathPrivate::_pathCurves' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickPathPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickCurve *>
    #      QQuickPathPrivate::_pathCurves
    address = self.uglySide.call(
        'ritual_get_17QQuickPathPrivate11_pathCurves',
    )
    from . import QQuickCurve
    return QList[QQuickCurve]._cuteInside(address, self)

  @_pathTexts.GET
  def _getPathTexts(self) -> QList[QQuickPathText]:
    """
    Reads Qt's data member 'QList<QQuickPathText *>
    QQuickPathPrivate::_pathTexts' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickPathPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickPathText *>
    #      QQuickPathPrivate::_pathTexts
    address = self.uglySide.call(
        'ritual_get_17QQuickPathPrivate10_pathTexts',
    )
    from . import QQuickPathText
    return QList[QQuickPathText]._cuteInside(address, self)

  @prevBez.GET
  def _getPrevBez(self) -> QQuickCachedBezier:
    """
    Reads Qt's data member 'QQuickCachedBezier QQuickPathPrivate::prevBez' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPathPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQuickCachedBezier QQuickPathPrivate::prevBez
    address = self.uglySide.call('ritual_get_17QQuickPathPrivate7prevBez')
    from . import QQuickCachedBezier
    return QQuickCachedBezier._cuteInside(address, self)

  @pathLength.GET
  def _getPathLength(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathPrivate::pathLength'.
    """
    #  reads the data member qreal QQuickPathPrivate::pathLength
    return self.uglySide.call('ritual_get_17QQuickPathPrivate10pathLength')

  @scale.GET
  def _getScale(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QQuickPathPrivate::scale' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickPathPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSizeF QQuickPathPrivate::scale
    address = self.uglySide.call('ritual_get_17QQuickPathPrivate5scale')
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @closed.GET
  def _getClosed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathPrivate::closed'.
    """
    #  reads the data member bool QQuickPathPrivate::closed
    return self.uglySide.call('ritual_get_17QQuickPathPrivate6closed')

  @componentComplete.GET
  def _getComponentComplete(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathPrivate::componentComplete'.
    """
    #  reads the data member bool QQuickPathPrivate::componentComplete
    return self.uglySide.call(
        'ritual_get_17QQuickPathPrivate17componentComplete',
    )

  @isShapePath.GET
  def _getIsShapePath(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathPrivate::isShapePath'.
    """
    #  reads the data member bool QQuickPathPrivate::isShapePath
    return self.uglySide.call('ritual_get_17QQuickPathPrivate11isShapePath')

  @simplify.GET
  def _getSimplify(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathPrivate::simplify'.
    """
    #  reads the data member bool QQuickPathPrivate::simplify
    return self.uglySide.call('ritual_get_17QQuickPathPrivate8simplify')

  @processPending.GET
  def _getProcessPending(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathPrivate::processPending'.
    """
    #  reads the data member bool QQuickPathPrivate::processPending
    return self.uglySide.call(
        'ritual_get_17QQuickPathPrivate14processPending',
    )

  @asynchronous.GET
  def _getAsynchronous(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathPrivate::asynchronous'.
    """
    #  reads the data member bool QQuickPathPrivate::asynchronous
    return self.uglySide.call('ritual_get_17QQuickPathPrivate12asynchronous')

  @useCustomPath.GET
  def _getUseCustomPath(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathPrivate::useCustomPath'.
    """
    #  reads the data member bool QQuickPathPrivate::useCustomPath
    return self.uglySide.call(
        'ritual_get_17QQuickPathPrivate13useCustomPath',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_path.SET
  def _setPath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath QQuickPathPrivate::_path'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('_path', value, QPainterPath)
    #  writes the data member QPainterPath QQuickPathPrivate::_path
    self.uglySide.call(
        'ritual_set_17QQuickPathPrivate5_path', self._valueOf(value),
    )

  @_pathElements.SET
  def _setPathElements(self, value: QList[QQuickPathElement]) -> None:
    """
    Writes Qt's data member 'QList<QQuickPathElement *>
    QQuickPathPrivate::_pathElements'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickPathElement
    if isinstance(value, (list, tuple)):
      value = QList[QQuickPathElement](value)
    if not isinstance(value, QList[QQuickPathElement]):
      raise TypeException('_pathElements', value, QList[QQuickPathElement])
    #  writes the data member QList<QQuickPathElement *>
    #      QQuickPathPrivate::_pathElements
    self.uglySide.call(
        'ritual_set_17QQuickPathPrivate13_pathElements',
        self._valueOf(value),
    )

  @_pointCache.SET
  def _setPointCache(self, value: QList[QPointF]) -> None:
    """
    Writes Qt's data member 'QList<QPointF> QQuickPathPrivate::_pointCache'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if isinstance(value, (list, tuple)):
      value = QList[QPointF](value)
    if not isinstance(value, QList[QPointF]):
      raise TypeException('_pointCache', value, QList[QPointF])
    #  writes the data member QList<QPointF> QQuickPathPrivate::_pointCache
    self.uglySide.call(
        'ritual_set_17QQuickPathPrivate11_pointCache', self._valueOf(value),
    )

  @_attributePoints.SET
  def _setAttributePoints(
      self,
      value: QList[QQuickPath.AttributePoint],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQuickPath::AttributePoint>
    QQuickPathPrivate::_attributePoints'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickPath.AttributePoint](value)
    if not isinstance(value, QList[QQuickPath.AttributePoint]):
      raise TypeException(
          '_attributePoints', value, QList[QQuickPath.AttributePoint])
    #  writes the data member QList<QQuickPath::AttributePoint>
    #      QQuickPathPrivate::_attributePoints
    self.uglySide.call(
        'ritual_set_17QQuickPathPrivate16_attributePoints',
        self._valueOf(value),
    )

  @_attributes.SET
  def _setAttributes(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQuickPathPrivate::_attributes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('_attributes', value, QStringList)
    #  writes the data member QStringList QQuickPathPrivate::_attributes
    self.uglySide.call(
        'ritual_set_17QQuickPathPrivate11_attributes', self._valueOf(value),
    )

  @_pathCurves.SET
  def _setPathCurves(self, value: QList[QQuickCurve]) -> None:
    """
    Writes Qt's data member 'QList<QQuickCurve *>
    QQuickPathPrivate::_pathCurves'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickCurve
    if isinstance(value, (list, tuple)):
      value = QList[QQuickCurve](value)
    if not isinstance(value, QList[QQuickCurve]):
      raise TypeException('_pathCurves', value, QList[QQuickCurve])
    #  writes the data member QList<QQuickCurve *>
    #      QQuickPathPrivate::_pathCurves
    self.uglySide.call(
        'ritual_set_17QQuickPathPrivate11_pathCurves', self._valueOf(value),
    )

  @_pathTexts.SET
  def _setPathTexts(self, value: QList[QQuickPathText]) -> None:
    """
    Writes Qt's data member 'QList<QQuickPathText *>
    QQuickPathPrivate::_pathTexts'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickPathText
    if isinstance(value, (list, tuple)):
      value = QList[QQuickPathText](value)
    if not isinstance(value, QList[QQuickPathText]):
      raise TypeException('_pathTexts', value, QList[QQuickPathText])
    #  writes the data member QList<QQuickPathText *>
    #      QQuickPathPrivate::_pathTexts
    self.uglySide.call(
        'ritual_set_17QQuickPathPrivate10_pathTexts', self._valueOf(value),
    )

  @prevBez.SET
  def _setPrevBez(self, value: QQuickCachedBezier) -> None:
    """
    Writes Qt's data member 'QQuickCachedBezier QQuickPathPrivate::prevBez'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickCachedBezier
    if not isinstance(value, QQuickCachedBezier):
      raise TypeException('prevBez', value, QQuickCachedBezier)
    #  writes the data member QQuickCachedBezier QQuickPathPrivate::prevBez
    self.uglySide.call(
        'ritual_set_17QQuickPathPrivate7prevBez', self._valueOf(value),
    )

  @pathLength.SET
  def _setPathLength(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathPrivate::pathLength'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pathLength', value, int, float)
    #  writes the data member qreal QQuickPathPrivate::pathLength
    self.uglySide.call('ritual_set_17QQuickPathPrivate10pathLength', value)

  @scale.SET
  def _setScale(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QQuickPathPrivate::scale'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('scale', value, QSizeF)
    #  writes the data member QSizeF QQuickPathPrivate::scale
    self.uglySide.call(
        'ritual_set_17QQuickPathPrivate5scale', self._valueOf(value),
    )

  @closed.SET
  def _setClosed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathPrivate::closed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('closed', value, bool)
    #  writes the data member bool QQuickPathPrivate::closed
    self.uglySide.call('ritual_set_17QQuickPathPrivate6closed', value)

  @componentComplete.SET
  def _setComponentComplete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathPrivate::componentComplete'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('componentComplete', value, bool)
    #  writes the data member bool QQuickPathPrivate::componentComplete
    self.uglySide.call(
        'ritual_set_17QQuickPathPrivate17componentComplete', value,
    )

  @isShapePath.SET
  def _setIsShapePath(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathPrivate::isShapePath'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isShapePath', value, bool)
    #  writes the data member bool QQuickPathPrivate::isShapePath
    self.uglySide.call('ritual_set_17QQuickPathPrivate11isShapePath', value)

  @simplify.SET
  def _setSimplify(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathPrivate::simplify'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('simplify', value, bool)
    #  writes the data member bool QQuickPathPrivate::simplify
    self.uglySide.call('ritual_set_17QQuickPathPrivate8simplify', value)

  @processPending.SET
  def _setProcessPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathPrivate::processPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('processPending', value, bool)
    #  writes the data member bool QQuickPathPrivate::processPending
    self.uglySide.call(
        'ritual_set_17QQuickPathPrivate14processPending', value,
    )

  @asynchronous.SET
  def _setAsynchronous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathPrivate::asynchronous'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('asynchronous', value, bool)
    #  writes the data member bool QQuickPathPrivate::asynchronous
    self.uglySide.call('ritual_set_17QQuickPathPrivate12asynchronous', value)

  @useCustomPath.SET
  def _setUseCustomPath(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathPrivate::useCustomPath'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useCustomPath', value, bool)
    #  writes the data member bool QQuickPathPrivate::useCustomPath
    self.uglySide.call(
        'ritual_set_17QQuickPathPrivate13useCustomPath', value,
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
    Notes what was given, for Qt's 'QQuickPathPrivate::QQuickPathPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathprivate.html#QQuickPathPrivate
    """
    #  QQuickPathPrivate::QQuickPathPrivate()
    self._noteCreation(QQuickPathPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickPathPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickPath]:
    """
    Calls Qt's 'QQuickPath *QQuickPathPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathprivate.html#q_func

    Returns
    -------

    Optional[QQuickPath]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPath *QQuickPathPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QQuickPathPrivate6q_funcEv')
    return QQuickPath._cuteAt(address)

  @overload(QQuickPathElement)
  @overload(NoneType)
  @overload(QQuickPathElement, ProcessPathPolicy)
  @overload(NoneType, ProcessPathPolicy)
  def appendPathElement(
      self,
      pathElement: Optional[QQuickPathElement],
      processPathPolicy: ProcessPathPolicy = ProcessPathPolicy.Process,
  ) -> None:
    """
    Calls Qt's 'void QQuickPathPrivate::appendPathElement(QQuickPathElement
    *pathElement, ProcessPathPolicy processPathPolicy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathprivate.html#appendPathElement

    Parameters
    ----------

    pathElement : Optional[QQuickPathElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    processPathPolicy : ProcessPathPolicy
      Passed on as its number. May be left out, as in Qt: it is then
      ProcessPathPolicy.Process.
    """
    #  void QQuickPathPrivate::appendPathElement(QQuickPathElement
    #      *pathElement, ProcessPathPolicy processPathPolicy)
    self.uglySide.call(
        'ritual_ZN17QQuickPathPrivate17appendPathElementEP17QQuickPathEleme'
        'ntNS_17ProcessPathPolicyE',
        self._addressOf(pathElement), processPathPolicy.value,
    )

  def removeLastPathElement(self) -> None:
    """
    Calls Qt's 'void QQuickPathPrivate::removeLastPathElement()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathprivate.html#removeLastPathElement
    """
    #  void QQuickPathPrivate::removeLastPathElement()
    self.uglySide.call(
        'ritual_ZN17QQuickPathPrivate21removeLastPathElementEv',
    )

  @overload(int, QQuickPathElement)
  @overload(int, NoneType)
  def replacePathElement(
      self,
      position: int,
      pathElement: Optional[QQuickPathElement],
  ) -> None:
    """
    Calls Qt's 'void QQuickPathPrivate::replacePathElement(qsizetype
    position, QQuickPathElement *pathElement)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathprivate.html#replacePathElement

    Parameters
    ----------

    position : int
      Passed on as it is.

    pathElement : Optional[QQuickPathElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPathPrivate::replacePathElement(qsizetype position,
    #      QQuickPathElement *pathElement)
    self.uglySide.call(
        'ritual_ZN17QQuickPathPrivate18replacePathElementExP17QQuickPathEle'
        'ment',
        position, self._addressOf(pathElement),
    )

  @overload()
  @overload(DeleteElementPolicy)
  def clearPathElements(
      self,
      deleteElementPolicy: DeleteElementPolicy = (
          DeleteElementPolicy.DontDelete),
  ) -> None:
    """
    Calls Qt's 'void QQuickPathPrivate::clearPathElements(DeleteElementPolicy
    deleteElementPolicy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathprivate.html#clearPathElements

    Parameters
    ----------

    deleteElementPolicy : DeleteElementPolicy
      Passed on as its number. May be left out, as in Qt: it is then
      DeleteElementPolicy.DontDelete.
    """
    #  void QQuickPathPrivate::clearPathElements(DeleteElementPolicy
    #      deleteElementPolicy)
    self.uglySide.call(
        'ritual_ZN17QQuickPathPrivate17clearPathElementsENS_19DeleteElement'
        'PolicyE',
        deleteElementPolicy.value,
    )

  @overload(QQuickPathElement)
  @overload(NoneType)
  def enablePathElement(
      self,
      pathElement: Optional[QQuickPathElement],
  ) -> None:
    """
    Calls Qt's 'void QQuickPathPrivate::enablePathElement(QQuickPathElement
    *pathElement)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathprivate.html#enablePathElement

    Parameters
    ----------

    pathElement : Optional[QQuickPathElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPathPrivate::enablePathElement(QQuickPathElement
    #      *pathElement)
    self.uglySide.call(
        'ritual_ZN17QQuickPathPrivate17enablePathElementEP17QQuickPathEleme'
        'nt',
        self._addressOf(pathElement),
    )

  @overload(QQuickPathElement)
  @overload(NoneType)
  def disablePathElement(
      self,
      pathElement: Optional[QQuickPathElement],
  ) -> None:
    """
    Calls Qt's 'void QQuickPathPrivate::disablePathElement(QQuickPathElement
    *pathElement)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathprivate.html#disablePathElement

    Parameters
    ----------

    pathElement : Optional[QQuickPathElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPathPrivate::disablePathElement(QQuickPathElement
    #      *pathElement)
    self.uglySide.call(
        'ritual_ZN17QQuickPathPrivate18disablePathElementEP17QQuickPathElem'
        'ent',
        self._addressOf(pathElement),
    )
