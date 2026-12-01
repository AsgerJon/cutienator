"""
QQuickShapeFillRunnable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapegenericrenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickShapeFillRunnable to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QList, QObject, QRunnable
from . import QQuickShapeGenericRenderer
from ..QtQuick import QSGGeometry

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShapeFillRunnable(QObject, QRunnable):
  """
  The cute side of Qt's QQuickShapeFillRunnable: a plain Python object
  standing in front of one C++ QQuickShapeFillRunnable.

  It is built on the cute 'QObject', as Qt's QQuickShapeFillRunnable is built
  on Qt's QObject, and has everything that class has. It is built on the cute
  'QRunnable' as well, as Qt's QQuickShapeFillRunnable is built on Qt's
  QRunnable too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickShapeFillRunnable that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject', 'run', 'done'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QQuickShapeFillRunnable that
  Python can read are attributes, 8 in all: 'orphaned', 'path', 'fillColor',
  'supportsElementIndexUint', 'triangulationScale', 'fillVertices',
  'fillIndices', 'indexType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickShapeFillRunnable::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickShapeFillRunnable::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 2 not a gap; 2 leans on
  'QQuickShapeFillRunnable.

  What to expect
  --------------

  - The C++ QQuickShapeFillRunnable is created at the first use, not by
    'QQuickShapeFillRunnable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickShapeFillRunnable.
  - Qt tells when it has removed the C++ QQuickShapeFillRunnable. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickShapeFillRunnable that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapeFillRunnable'
  #  The signals Qt declares in QQuickShapeFillRunnable, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('done',)

  #  Qt's QQuickShapeFillRunnable is built on more than one class. The part
  #  of a C++ QQuickShapeFillRunnable that belongs to a class after the first
  #  begins somewhere inside the object, and the ritual named for that class
  #  gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QRunnable': 'ritual_cast_QQuickShapeFillRunnable_QRunnable',
  }

  #  A C++ QQuickShapeFillRunnable Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickShapeFillRunnable'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickShapeFillRunnable, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  orphaned = Field()
  path = Field()
  fillColor = Field()
  supportsElementIndexUint = Field()
  triangulationScale = Field()
  fillVertices = Field()
  fillIndices = Field()
  indexType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @orphaned.GET
  def _getOrphaned(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickShapeFillRunnable::orphaned'.
    """
    #  reads the data member bool QQuickShapeFillRunnable::orphaned
    return self.uglySide.call(
        'ritual_get_23QQuickShapeFillRunnable8orphaned',
    )

  @path.GET
  def _getPath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath QQuickShapeFillRunnable::path' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickShapeFillRunnable. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPainterPath QQuickShapeFillRunnable::path
    address = self.uglySide.call('ritual_get_23QQuickShapeFillRunnable4path')
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @fillColor.GET
  def _getFillColor(self) -> QQuickShapeGenericRenderer.Color4ub:
    """
    Reads Qt's data member 'QQuickShapeGenericRenderer::Color4ub
    QQuickShapeFillRunnable::fillColor' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickShapeFillRunnable. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickShapeGenericRenderer::Color4ub
    #      QQuickShapeFillRunnable::fillColor
    address = self.uglySide.call(
        'ritual_get_23QQuickShapeFillRunnable9fillColor',
    )
    return QQuickShapeGenericRenderer.Color4ub._cuteInside(address, self)

  @supportsElementIndexUint.GET
  def _getSupportsElementIndexUint(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickShapeFillRunnable::supportsElementIndexUint'.
    """
    #  reads the data member bool
    #      QQuickShapeFillRunnable::supportsElementIndexUint
    return self.uglySide.call(
        'ritual_get_23QQuickShapeFillRunnable24supportsElementIndexUint',
    )

  @triangulationScale.GET
  def _getTriangulationScale(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickShapeFillRunnable::triangulationScale'.
    """
    #  reads the data member qreal
    #      QQuickShapeFillRunnable::triangulationScale
    return self.uglySide.call(
        'ritual_get_23QQuickShapeFillRunnable18triangulationScale',
    )

  @fillVertices.GET
  def _getFillVertices(self) -> QList[QSGGeometry.ColoredPoint2D]:
    """
    Reads Qt's data member 'QQuickShapeGenericRenderer::VertexContainerType
    QQuickShapeFillRunnable::fillVertices' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickShapeFillRunnable. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickShapeGenericRenderer::VertexContainerType
    #      QQuickShapeFillRunnable::fillVertices
    address = self.uglySide.call(
        'ritual_get_23QQuickShapeFillRunnable12fillVertices',
    )
    return QList[QSGGeometry.ColoredPoint2D]._cuteInside(address, self)

  @fillIndices.GET
  def _getFillIndices(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QQuickShapeGenericRenderer::IndexContainerType
    QQuickShapeFillRunnable::fillIndices' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickShapeFillRunnable. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickShapeGenericRenderer::IndexContainerType
    #      QQuickShapeFillRunnable::fillIndices
    address = self.uglySide.call(
        'ritual_get_23QQuickShapeFillRunnable11fillIndices',
    )
    return QList['quint32']._cuteInside(address, self)

  @indexType.GET
  def _getIndexType(self) -> QSGGeometry.Type:
    """
    Reads Qt's data member 'QSGGeometry::Type
    QQuickShapeFillRunnable::indexType'.
    """
    #  reads the data member QSGGeometry::Type
    #      QQuickShapeFillRunnable::indexType
    return QSGGeometry.Type(self.uglySide.call(
        'ritual_get_23QQuickShapeFillRunnable9indexType',
    ))

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickShapeFillRunnable::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapefillrunnable.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickShapeFillRunnable::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuickShapeFillRunnable10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @orphaned.SET
  def _setOrphaned(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickShapeFillRunnable::orphaned'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('orphaned', value, bool)
    #  writes the data member bool QQuickShapeFillRunnable::orphaned
    self.uglySide.call(
        'ritual_set_23QQuickShapeFillRunnable8orphaned', value,
    )

  @path.SET
  def _setPath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath QQuickShapeFillRunnable::path'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('path', value, QPainterPath)
    #  writes the data member QPainterPath QQuickShapeFillRunnable::path
    self.uglySide.call(
        'ritual_set_23QQuickShapeFillRunnable4path', self._valueOf(value),
    )

  @fillColor.SET
  def _setFillColor(
      self,
      value: QQuickShapeGenericRenderer.Color4ub,
  ) -> None:
    """
    Writes Qt's data member 'QQuickShapeGenericRenderer::Color4ub
    QQuickShapeFillRunnable::fillColor'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShapeGenericRenderer.Color4ub):
      raise TypeException(
          'fillColor', value, QQuickShapeGenericRenderer.Color4ub)
    #  writes the data member QQuickShapeGenericRenderer::Color4ub
    #      QQuickShapeFillRunnable::fillColor
    self.uglySide.call(
        'ritual_set_23QQuickShapeFillRunnable9fillColor',
        self._valueOf(value),
    )

  @supportsElementIndexUint.SET
  def _setSupportsElementIndexUint(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickShapeFillRunnable::supportsElementIndexUint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('supportsElementIndexUint', value, bool)
    #  writes the data member bool
    #      QQuickShapeFillRunnable::supportsElementIndexUint
    self.uglySide.call(
        'ritual_set_23QQuickShapeFillRunnable24supportsElementIndexUint',
        value,
    )

  @triangulationScale.SET
  def _setTriangulationScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickShapeFillRunnable::triangulationScale'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('triangulationScale', value, int, float)
    #  writes the data member qreal
    #      QQuickShapeFillRunnable::triangulationScale
    self.uglySide.call(
        'ritual_set_23QQuickShapeFillRunnable18triangulationScale', value,
    )

  @fillVertices.SET
  def _setFillVertices(
      self,
      value: QList[QSGGeometry.ColoredPoint2D],
  ) -> None:
    """
    Writes Qt's data member 'QQuickShapeGenericRenderer::VertexContainerType
    QQuickShapeFillRunnable::fillVertices'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSGGeometry.ColoredPoint2D](value)
    if not isinstance(value, QList[QSGGeometry.ColoredPoint2D]):
      raise TypeException(
          'fillVertices', value, QList[QSGGeometry.ColoredPoint2D])
    #  writes the data member QQuickShapeGenericRenderer::VertexContainerType
    #      QQuickShapeFillRunnable::fillVertices
    self.uglySide.call(
        'ritual_set_23QQuickShapeFillRunnable12fillVertices',
        self._valueOf(value),
    )

  @fillIndices.SET
  def _setFillIndices(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QQuickShapeGenericRenderer::IndexContainerType
    QQuickShapeFillRunnable::fillIndices'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('fillIndices', value, QList['quint32'])
    #  writes the data member QQuickShapeGenericRenderer::IndexContainerType
    #      QQuickShapeFillRunnable::fillIndices
    self.uglySide.call(
        'ritual_set_23QQuickShapeFillRunnable11fillIndices',
        self._valueOf(value),
    )

  @indexType.SET
  def _setIndexType(self, value: QSGGeometry.Type) -> None:
    """
    Writes Qt's data member 'QSGGeometry::Type
    QQuickShapeFillRunnable::indexType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSGGeometry.Type):
      raise TypeException('indexType', value, QSGGeometry.Type)
    #  writes the data member QSGGeometry::Type
    #      QQuickShapeFillRunnable::indexType
    self.uglySide.call(
        'ritual_set_23QQuickShapeFillRunnable9indexType', value.value,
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
    Qt's 'QQuickShapeFillRunnable::QQuickShapeFillRunnable()': leans on
    'QQuickShapeFillRunnable::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickShapeFillRunnable.__init__' has no cute function yet. Qt's "
        "'QQuickShapeFillRunnable::QQuickShapeFillRunnable()': leans on "
        "'QQuickShapeFillRunnable::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def run(self) -> None:
    """
    Calls Qt's 'void QQuickShapeFillRunnable::run()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapefillrunnable.html#run
    """
    #  void QQuickShapeFillRunnable::run()
    self.uglySide.call('ritual_ZN23QQuickShapeFillRunnable3runEv')

  @overload(THIS)
  @overload(NoneType)
  def done(self, self_: Optional[QQuickShapeFillRunnable]) -> None:
    """
    Calls Qt's 'void QQuickShapeFillRunnable::done(QQuickShapeFillRunnable
    *self_)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapefillrunnable.html#done

    Parameters
    ----------

    self_ : Optional[QQuickShapeFillRunnable]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeFillRunnable::done(QQuickShapeFillRunnable *self_)
    self.uglySide.call(
        'ritual_ZN23QQuickShapeFillRunnable4doneEPS_',
        self._addressOf(self_),
    )
