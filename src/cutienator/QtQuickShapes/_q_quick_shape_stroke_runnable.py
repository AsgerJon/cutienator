"""
QQuickShapeStrokeRunnable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapegenericrenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickShapeStrokeRunnable to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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


class QQuickShapeStrokeRunnable(QObject, QRunnable):
  """
  The cute side of Qt's QQuickShapeStrokeRunnable: a plain Python object
  standing in front of one C++ QQuickShapeStrokeRunnable.

  It is built on the cute 'QObject', as Qt's QQuickShapeStrokeRunnable is
  built on Qt's QObject, and has everything that class has. It is built on
  the cute 'QRunnable' as well, as Qt's QQuickShapeStrokeRunnable is built on
  Qt's QRunnable too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickShapeStrokeRunnable that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject', 'run', 'done'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QQuickShapeStrokeRunnable that
  Python can read are attributes, 7 in all: 'orphaned', 'path', 'pen',
  'strokeColor', 'clipSize', 'triangulationScale', 'strokeVertices'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickShapeStrokeRunnable::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuickShapeStrokeRunnable::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 2 not a gap; 2 leans on
  'QQuickShapeStrokeRunnable.

  What to expect
  --------------

  - The C++ QQuickShapeStrokeRunnable is created at the first use, not by
    'QQuickShapeStrokeRunnable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickShapeStrokeRunnable.
  - Qt tells when it has removed the C++ QQuickShapeStrokeRunnable. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickShapeStrokeRunnable that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapeStrokeRunnable'
  #  The signals Qt declares in QQuickShapeStrokeRunnable, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('done',)

  #  Qt's QQuickShapeStrokeRunnable is built on more than one class. The part
  #  of a C++ QQuickShapeStrokeRunnable that belongs to a class after the
  #  first begins somewhere inside the object, and the ritual named for that
  #  class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QRunnable': 'ritual_cast_QQuickShapeStrokeRunnable_QRunnable',
  }

  #  A C++ QQuickShapeStrokeRunnable Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickShapeStrokeRunnable'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickShapeStrokeRunnable, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  orphaned = Field()
  path = Field()
  pen = Field()
  strokeColor = Field()
  clipSize = Field()
  triangulationScale = Field()
  strokeVertices = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @orphaned.GET
  def _getOrphaned(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickShapeStrokeRunnable::orphaned'.
    """
    #  reads the data member bool QQuickShapeStrokeRunnable::orphaned
    return self.uglySide.call(
        'ritual_get_25QQuickShapeStrokeRunnable8orphaned',
    )

  @path.GET
  def _getPath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath QQuickShapeStrokeRunnable::path' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickShapeStrokeRunnable. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPainterPath QQuickShapeStrokeRunnable::path
    address = self.uglySide.call(
        'ritual_get_25QQuickShapeStrokeRunnable4path',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @pen.GET
  def _getPen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QQuickShapeStrokeRunnable::pen' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickShapeStrokeRunnable. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPen QQuickShapeStrokeRunnable::pen
    address = self.uglySide.call(
        'ritual_get_25QQuickShapeStrokeRunnable3pen',
    )
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @strokeColor.GET
  def _getStrokeColor(self) -> QQuickShapeGenericRenderer.Color4ub:
    """
    Reads Qt's data member 'QQuickShapeGenericRenderer::Color4ub
    QQuickShapeStrokeRunnable::strokeColor' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickShapeStrokeRunnable. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickShapeGenericRenderer::Color4ub
    #      QQuickShapeStrokeRunnable::strokeColor
    address = self.uglySide.call(
        'ritual_get_25QQuickShapeStrokeRunnable11strokeColor',
    )
    return QQuickShapeGenericRenderer.Color4ub._cuteInside(address, self)

  @clipSize.GET
  def _getClipSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuickShapeStrokeRunnable::clipSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickShapeStrokeRunnable. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QQuickShapeStrokeRunnable::clipSize
    address = self.uglySide.call(
        'ritual_get_25QQuickShapeStrokeRunnable8clipSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @triangulationScale.GET
  def _getTriangulationScale(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickShapeStrokeRunnable::triangulationScale'.
    """
    #  reads the data member qreal
    #      QQuickShapeStrokeRunnable::triangulationScale
    return self.uglySide.call(
        'ritual_get_25QQuickShapeStrokeRunnable18triangulationScale',
    )

  @strokeVertices.GET
  def _getStrokeVertices(self) -> QList[QSGGeometry.ColoredPoint2D]:
    """
    Reads Qt's data member 'QQuickShapeGenericRenderer::VertexContainerType
    QQuickShapeStrokeRunnable::strokeVertices' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickShapeStrokeRunnable. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickShapeGenericRenderer::VertexContainerType
    #      QQuickShapeStrokeRunnable::strokeVertices
    address = self.uglySide.call(
        'ritual_get_25QQuickShapeStrokeRunnable14strokeVertices',
    )
    return QList[QSGGeometry.ColoredPoint2D]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickShapeStrokeRunnable::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapestrokerunnable.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickShapeStrokeRunnable::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickShapeStrokeRunnable10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @orphaned.SET
  def _setOrphaned(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickShapeStrokeRunnable::orphaned'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('orphaned', value, bool)
    #  writes the data member bool QQuickShapeStrokeRunnable::orphaned
    self.uglySide.call(
        'ritual_set_25QQuickShapeStrokeRunnable8orphaned', value,
    )

  @path.SET
  def _setPath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath QQuickShapeStrokeRunnable::path'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('path', value, QPainterPath)
    #  writes the data member QPainterPath QQuickShapeStrokeRunnable::path
    self.uglySide.call(
        'ritual_set_25QQuickShapeStrokeRunnable4path', self._valueOf(value),
    )

  @pen.SET
  def _setPen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QQuickShapeStrokeRunnable::pen'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('pen', value, QPen)
    #  writes the data member QPen QQuickShapeStrokeRunnable::pen
    self.uglySide.call(
        'ritual_set_25QQuickShapeStrokeRunnable3pen', self._valueOf(value),
    )

  @strokeColor.SET
  def _setStrokeColor(
      self,
      value: QQuickShapeGenericRenderer.Color4ub,
  ) -> None:
    """
    Writes Qt's data member 'QQuickShapeGenericRenderer::Color4ub
    QQuickShapeStrokeRunnable::strokeColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShapeGenericRenderer.Color4ub):
      raise TypeException(
          'strokeColor', value, QQuickShapeGenericRenderer.Color4ub)
    #  writes the data member QQuickShapeGenericRenderer::Color4ub
    #      QQuickShapeStrokeRunnable::strokeColor
    self.uglySide.call(
        'ritual_set_25QQuickShapeStrokeRunnable11strokeColor',
        self._valueOf(value),
    )

  @clipSize.SET
  def _setClipSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuickShapeStrokeRunnable::clipSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('clipSize', value, QSize)
    #  writes the data member QSize QQuickShapeStrokeRunnable::clipSize
    self.uglySide.call(
        'ritual_set_25QQuickShapeStrokeRunnable8clipSize',
        self._valueOf(value),
    )

  @triangulationScale.SET
  def _setTriangulationScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickShapeStrokeRunnable::triangulationScale'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('triangulationScale', value, int, float)
    #  writes the data member qreal
    #      QQuickShapeStrokeRunnable::triangulationScale
    self.uglySide.call(
        'ritual_set_25QQuickShapeStrokeRunnable18triangulationScale', value,
    )

  @strokeVertices.SET
  def _setStrokeVertices(
      self,
      value: QList[QSGGeometry.ColoredPoint2D],
  ) -> None:
    """
    Writes Qt's data member 'QQuickShapeGenericRenderer::VertexContainerType
    QQuickShapeStrokeRunnable::strokeVertices'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSGGeometry.ColoredPoint2D](value)
    if not isinstance(value, QList[QSGGeometry.ColoredPoint2D]):
      raise TypeException(
          'strokeVertices', value, QList[QSGGeometry.ColoredPoint2D])
    #  writes the data member QQuickShapeGenericRenderer::VertexContainerType
    #      QQuickShapeStrokeRunnable::strokeVertices
    self.uglySide.call(
        'ritual_set_25QQuickShapeStrokeRunnable14strokeVertices',
        self._valueOf(value),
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
    Qt's 'QQuickShapeStrokeRunnable::QQuickShapeStrokeRunnable()': leans on
    'QQuickShapeStrokeRunnable::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickShapeStrokeRunnable.__init__' has no cute function yet. "
        "Qt's 'QQuickShapeStrokeRunnable::QQuickShapeStrokeRunnable()': "
        "leans on "
        "'QQuickShapeStrokeRunnable::qt_metacall(QMetaObject::Call, int, "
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
    Calls Qt's 'void QQuickShapeStrokeRunnable::run()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapestrokerunnable.html#run
    """
    #  void QQuickShapeStrokeRunnable::run()
    self.uglySide.call('ritual_ZN25QQuickShapeStrokeRunnable3runEv')

  @overload(THIS)
  @overload(NoneType)
  def done(self, self_: Optional[QQuickShapeStrokeRunnable]) -> None:
    """
    Calls Qt's 'void
    QQuickShapeStrokeRunnable::done(QQuickShapeStrokeRunnable *self_)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapestrokerunnable.html#done

    Parameters
    ----------

    self_ : Optional[QQuickShapeStrokeRunnable]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeStrokeRunnable::done(QQuickShapeStrokeRunnable *self_)
    self.uglySide.call(
        'ritual_ZN25QQuickShapeStrokeRunnable4doneEPS_',
        self._addressOf(self_),
    )
