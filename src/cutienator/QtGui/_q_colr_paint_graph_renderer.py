"""
QColrPaintGraphRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcolrpaintgraphrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QColrPaintGraphRenderer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QGradient, QPainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRect, QRectF
  from . import QColor, QImage, QPainterPath, QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QImage = WAIT['QImage']
  QPainterPath = WAIT['QPainterPath']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QColrPaintGraphRenderer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QColrPaintGraphRenderer: a plain Python object
  standing in front of one C++ QColrPaintGraphRenderer.

  C++ hands a QColrPaintGraphRenderer around as a copy, so every C++
  QColrPaintGraphRenderer behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QColrPaintGraphRenderer that has a ritual and that
  Python can call so far, 18 names in all: 'setBoundingRect', 'boundingRect',
  'currentTransform', 'currentPath', 'save', 'restore', 'appendPath',
  'setPath', 'prependTransform', 'setSolidColor', 'setCompositionMode',
  'drawCurrentPath', 'drawImage', 'setClip', 'beginCalculateBoundingBox',
  'beginRender', 'endRender', 'isRendering'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QColrPaintGraphRenderer that
  Python can read are attributes, 7 in all: 'm_image', 'm_painter',
  'm_currentTransform', 'm_boundingRect', 'm_currentPath', 'm_oldPaths',
  'm_oldTransforms'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QColrPaintGraphRenderer::~QColrPaintGraphRenderer()': the
    destructor: Python removes its C++ QColrPaintGraphRenderer by it, and has
    no other use for it.
  - Qt's 'void QColrPaintGraphRenderer::setRadialGradient(QPointF c0, qreal
    r0, QPointF c1, qreal r1, QGradient::Spread spread, const QGradientStops
    &gradientStops)': names 'QGradientStops', which has no cute class yet.
  - Qt's 'void QColrPaintGraphRenderer::setLinearGradient(QPointF p0, QPointF
    p1, QPointF p2, QGradient::Spread spread, const QGradientStops
    &gradientStops)': names 'QGradientStops', which has no cute class yet.
  - Qt's 'void QColrPaintGraphRenderer::setConicalGradient(QPointF center,
    qreal startAngle, qreal endAngle, QGradient::Spread spread, const
    QGradientStops &gradientStops)': names 'QGradientStops', which has no
    cute class yet.

  What to expect
  --------------

  - The C++ QColrPaintGraphRenderer is created at the first use, not by
    'QColrPaintGraphRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QColrPaintGraphRenderer back gives a copy the ritual
    made for Python, in a new cute QColrPaintGraphRenderer.
  - Each name of Qt's QColrPaintGraphRenderer that has no cute function yet,
    'setConicalGradient', 'setLinearGradient', 'setRadialGradient', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QColrPaintGraphRenderer'

  #  Qt's '~QColrPaintGraphRenderer()'. Naming it makes this a value class:
  #  Python owns every C++ QColrPaintGraphRenderer behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QColrPaintGraphRendererD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QColrPaintGraphRenderer, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_image = Field()
  m_painter = Field()
  m_currentTransform = Field()
  m_boundingRect = Field()
  m_currentPath = Field()
  m_oldPaths = Field()
  m_oldTransforms = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_image.GET
  def _getM_image(self) -> QImage:
    """
    Reads Qt's data member 'QImage QColrPaintGraphRenderer::m_image' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QColrPaintGraphRenderer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QImage QColrPaintGraphRenderer::m_image
    address = self.uglySide.call(
        'ritual_get_23QColrPaintGraphRenderer7m_image',
    )
    from . import QImage
    return QImage._cuteInside(address, self)

  @m_painter.GET
  def _getM_painter(self) -> Optional[QPainter]:
    """
    Reads Qt's data member 'QPainter * QColrPaintGraphRenderer::m_painter'.
    """
    #  reads the data member QPainter * QColrPaintGraphRenderer::m_painter
    address = self.uglySide.call(
        'ritual_get_23QColrPaintGraphRenderer9m_painter',
    )
    return QPainter._cuteAt(address)

  @m_currentTransform.GET
  def _getM_currentTransform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform
    QColrPaintGraphRenderer::m_currentTransform' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QColrPaintGraphRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QTransform
    #      QColrPaintGraphRenderer::m_currentTransform
    address = self.uglySide.call(
        'ritual_get_23QColrPaintGraphRenderer18m_currentTransform',
    )
    from . import QTransform
    return QTransform._cuteInside(address, self)

  @m_boundingRect.GET
  def _getM_boundingRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QColrPaintGraphRenderer::m_boundingRect'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QColrPaintGraphRenderer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRectF QColrPaintGraphRenderer::m_boundingRect
    address = self.uglySide.call(
        'ritual_get_23QColrPaintGraphRenderer14m_boundingRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_currentPath.GET
  def _getM_currentPath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath
    QColrPaintGraphRenderer::m_currentPath' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QColrPaintGraphRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QPainterPath
    #      QColrPaintGraphRenderer::m_currentPath
    address = self.uglySide.call(
        'ritual_get_23QColrPaintGraphRenderer13m_currentPath',
    )
    from . import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_oldPaths.GET
  def _getM_oldPaths(self) -> QList[QPainterPath]:
    """
    Reads Qt's data member 'QList<QPainterPath>
    QColrPaintGraphRenderer::m_oldPaths' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QColrPaintGraphRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QPainterPath>
    #      QColrPaintGraphRenderer::m_oldPaths
    address = self.uglySide.call(
        'ritual_get_23QColrPaintGraphRenderer10m_oldPaths',
    )
    from . import QPainterPath
    return QList[QPainterPath]._cuteInside(address, self)

  @m_oldTransforms.GET
  def _getM_oldTransforms(self) -> QList[QTransform]:
    """
    Reads Qt's data member 'QList<QTransform>
    QColrPaintGraphRenderer::m_oldTransforms' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QColrPaintGraphRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QTransform>
    #      QColrPaintGraphRenderer::m_oldTransforms
    address = self.uglySide.call(
        'ritual_get_23QColrPaintGraphRenderer15m_oldTransforms',
    )
    from . import QTransform
    return QList[QTransform]._cuteInside(address, self)

  def boundingRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QColrPaintGraphRenderer::boundingRect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#boundingRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QColrPaintGraphRenderer::boundingRect() const
    address = self.uglySide.call(
        'ritual_ZNK23QColrPaintGraphRenderer12boundingRectEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def currentTransform(self) -> QTransform:
    """
    Calls Qt's 'QTransform QColrPaintGraphRenderer::currentTransform()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#currentTransform

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QColrPaintGraphRenderer::currentTransform() const
    address = self.uglySide.call(
        'ritual_ZNK23QColrPaintGraphRenderer16currentTransformEv',
    )
    from . import QTransform
    return QTransform._cuteOwning(address)

  def currentPath(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QColrPaintGraphRenderer::currentPath() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#currentPath

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QColrPaintGraphRenderer::currentPath() const
    address = self.uglySide.call(
        'ritual_ZNK23QColrPaintGraphRenderer11currentPathEv',
    )
    from . import QPainterPath
    return QPainterPath._cuteOwning(address)

  def isRendering(self) -> bool:
    """
    Calls Qt's 'bool QColrPaintGraphRenderer::isRendering() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#isRendering
    """
    #  bool QColrPaintGraphRenderer::isRendering() const
    return self.uglySide.call(
        'ritual_ZNK23QColrPaintGraphRenderer11isRenderingEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_image.SET
  def _setM_image(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QColrPaintGraphRenderer::m_image'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QImage
    if not isinstance(value, QImage):
      raise TypeException('m_image', value, QImage)
    #  writes the data member QImage QColrPaintGraphRenderer::m_image
    self.uglySide.call(
        'ritual_set_23QColrPaintGraphRenderer7m_image', self._valueOf(value),
    )

  @m_painter.SET
  def _setM_painter(self, value: QPainter) -> None:
    """
    Writes Qt's data member 'QPainter * QColrPaintGraphRenderer::m_painter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QPainter, NoneType)):
      raise TypeException('m_painter', value, QPainter, NoneType)
    #  writes the data member QPainter * QColrPaintGraphRenderer::m_painter
    self.uglySide.call(
        'ritual_set_23QColrPaintGraphRenderer9m_painter',
        self._addressOf(value),
    )

  @m_currentTransform.SET
  def _setM_currentTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform
    QColrPaintGraphRenderer::m_currentTransform'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('m_currentTransform', value, QTransform)
    #  writes the data member QTransform
    #      QColrPaintGraphRenderer::m_currentTransform
    self.uglySide.call(
        'ritual_set_23QColrPaintGraphRenderer18m_currentTransform',
        self._valueOf(value),
    )

  @m_boundingRect.SET
  def _setM_boundingRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QColrPaintGraphRenderer::m_boundingRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_boundingRect', value, QRectF)
    #  writes the data member QRectF QColrPaintGraphRenderer::m_boundingRect
    self.uglySide.call(
        'ritual_set_23QColrPaintGraphRenderer14m_boundingRect',
        self._valueOf(value),
    )

  @m_currentPath.SET
  def _setM_currentPath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath
    QColrPaintGraphRenderer::m_currentPath'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_currentPath', value, QPainterPath)
    #  writes the data member QPainterPath
    #      QColrPaintGraphRenderer::m_currentPath
    self.uglySide.call(
        'ritual_set_23QColrPaintGraphRenderer13m_currentPath',
        self._valueOf(value),
    )

  @m_oldPaths.SET
  def _setM_oldPaths(self, value: QList[QPainterPath]) -> None:
    """
    Writes Qt's data member 'QList<QPainterPath>
    QColrPaintGraphRenderer::m_oldPaths'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QPainterPath
    if isinstance(value, (list, tuple)):
      value = QList[QPainterPath](value)
    if not isinstance(value, QList[QPainterPath]):
      raise TypeException('m_oldPaths', value, QList[QPainterPath])
    #  writes the data member QList<QPainterPath>
    #      QColrPaintGraphRenderer::m_oldPaths
    self.uglySide.call(
        'ritual_set_23QColrPaintGraphRenderer10m_oldPaths',
        self._valueOf(value),
    )

  @m_oldTransforms.SET
  def _setM_oldTransforms(self, value: QList[QTransform]) -> None:
    """
    Writes Qt's data member 'QList<QTransform>
    QColrPaintGraphRenderer::m_oldTransforms'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QTransform
    if isinstance(value, (list, tuple)):
      value = QList[QTransform](value)
    if not isinstance(value, QList[QTransform]):
      raise TypeException('m_oldTransforms', value, QList[QTransform])
    #  writes the data member QList<QTransform>
    #      QColrPaintGraphRenderer::m_oldTransforms
    self.uglySide.call(
        'ritual_set_23QColrPaintGraphRenderer15m_oldTransforms',
        self._valueOf(value),
    )

  @overload(QRectF)
  def setBoundingRect(self, boundingRect: QRectF) -> None:
    """
    Calls Qt's 'void QColrPaintGraphRenderer::setBoundingRect(QRectF
    boundingRect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#setBoundingRect

    Parameters
    ----------

    boundingRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QColrPaintGraphRenderer::setBoundingRect(QRectF boundingRect)
    self.uglySide.call(
        'ritual_ZN23QColrPaintGraphRenderer15setBoundingRectE6QRectF',
        self._valueOf(boundingRect),
    )

  @overload(QPainterPath)
  def setPath(self, path: QPainterPath) -> None:
    """
    Calls Qt's 'void QColrPaintGraphRenderer::setPath(const QPainterPath
    &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#setPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  void QColrPaintGraphRenderer::setPath(const QPainterPath &path)
    self.uglySide.call(
        'ritual_ZN23QColrPaintGraphRenderer7setPathERK12QPainterPath',
        self._valueOf(path),
    )

  @overload(QColor)
  def setSolidColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QColrPaintGraphRenderer::setSolidColor(QColor color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#setSolidColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QColrPaintGraphRenderer::setSolidColor(QColor color)
    self.uglySide.call(
        'ritual_ZN23QColrPaintGraphRenderer13setSolidColorE6QColor',
        self._valueOf(color),
    )

  @overload(QPainter.CompositionMode)
  def setCompositionMode(self, mode: QPainter.CompositionMode) -> None:
    """
    Calls Qt's 'void
    QColrPaintGraphRenderer::setCompositionMode(QPainter::CompositionMode
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#setCompositionMode

    Parameters
    ----------

    mode : QPainter.CompositionMode
      Passed on as its number.
    """
    #  void QColrPaintGraphRenderer::setCompositionMode(QPainter::
    #      CompositionMode mode)
    self.uglySide.call(
        'ritual_ZN23QColrPaintGraphRenderer18setCompositionModeEN8QPainter1'
        '5CompositionModeE',
        mode.value,
    )

  @overload(QRect)
  def setClip(self, rect: QRect) -> None:
    """
    Calls Qt's 'void QColrPaintGraphRenderer::setClip(QRect rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#setClip

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QColrPaintGraphRenderer::setClip(QRect rect)
    self.uglySide.call(
        'ritual_ZN23QColrPaintGraphRenderer7setClipE5QRect',
        self._valueOf(rect),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QColrPaintGraphRenderer:
    """
    Gives a new QColrPaintGraphRenderer made by Qt's copy constructor: a C++
    QColrPaintGraphRenderer of its own, which Python owns, holding what this
    one holds.
    """
    return QColrPaintGraphRenderer(self)

  def __deepcopy__(self, memo: dict) -> QColrPaintGraphRenderer:
    """As '__copy__': C++ copies a QColrPaintGraphRenderer whole."""
    return QColrPaintGraphRenderer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QColrPaintGraphRenderer::QColrPaintGraphRenderer()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html
    """
    #  QColrPaintGraphRenderer::QColrPaintGraphRenderer()
    self._noteCreation(QColrPaintGraphRenderer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QColrPaintGraphRendererC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QColrPaintGraphRenderer) -> None:
    """
    Notes what was given, for Qt's
    'QColrPaintGraphRenderer::QColrPaintGraphRenderer(const
    QColrPaintGraphRenderer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html

    Parameters
    ----------

    other : QColrPaintGraphRenderer
      Passed on as a value: Qt reads the C++ QColrPaintGraphRenderer, which
      stays Python's own.
    """
    #  QColrPaintGraphRenderer::QColrPaintGraphRenderer(const
    #      QColrPaintGraphRenderer &other)
    self._noteCreation(QColrPaintGraphRenderer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QColrPaintGraphRendererC1ERKS_',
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

  def save(self) -> None:
    """
    Calls Qt's 'void QColrPaintGraphRenderer::save()'.

    Qt's own words: https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#save
    """
    #  void QColrPaintGraphRenderer::save()
    self.uglySide.call('ritual_ZN23QColrPaintGraphRenderer4saveEv')

  def restore(self) -> None:
    """
    Calls Qt's 'void QColrPaintGraphRenderer::restore()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#restore
    """
    #  void QColrPaintGraphRenderer::restore()
    self.uglySide.call('ritual_ZN23QColrPaintGraphRenderer7restoreEv')

  @overload(QPainterPath)
  def appendPath(self, path: QPainterPath) -> None:
    """
    Calls Qt's 'void QColrPaintGraphRenderer::appendPath(const QPainterPath
    &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#appendPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  void QColrPaintGraphRenderer::appendPath(const QPainterPath &path)
    self.uglySide.call(
        'ritual_ZN23QColrPaintGraphRenderer10appendPathERK12QPainterPath',
        self._valueOf(path),
    )

  @overload(QTransform)
  def prependTransform(self, transform: QTransform) -> None:
    """
    Calls Qt's 'void QColrPaintGraphRenderer::prependTransform(const
    QTransform &transform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#prependTransform

    Parameters
    ----------

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QColrPaintGraphRenderer::prependTransform(const QTransform
    #      &transform)
    self.uglySide.call(
        'ritual_ZN23QColrPaintGraphRenderer16prependTransformERK10QTransfor'
        'm',
        self._valueOf(transform),
    )

  def drawCurrentPath(self) -> None:
    """
    Calls Qt's 'void QColrPaintGraphRenderer::drawCurrentPath()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#drawCurrentPath
    """
    #  void QColrPaintGraphRenderer::drawCurrentPath()
    self.uglySide.call(
        'ritual_ZN23QColrPaintGraphRenderer15drawCurrentPathEv',
    )

  @overload(QImage)
  def drawImage(self, image: QImage) -> None:
    """
    Calls Qt's 'void QColrPaintGraphRenderer::drawImage(const QImage
    &image)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#drawImage

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QColrPaintGraphRenderer::drawImage(const QImage &image)
    self.uglySide.call(
        'ritual_ZN23QColrPaintGraphRenderer9drawImageERK6QImage',
        self._valueOf(image),
    )

  def beginCalculateBoundingBox(self) -> None:
    """
    Calls Qt's 'void QColrPaintGraphRenderer::beginCalculateBoundingBox()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html
    """
    #  void QColrPaintGraphRenderer::beginCalculateBoundingBox()
    self.uglySide.call(
        'ritual_ZN23QColrPaintGraphRenderer25beginCalculateBoundingBoxEv',
    )

  @overload(float, QTransform)
  def beginRender(
      self,
      pixelSizeScale: float,
      transform: QTransform,
  ) -> None:
    """
    Calls Qt's 'void QColrPaintGraphRenderer::beginRender(qreal
    pixelSizeScale, const QTransform &transform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#beginRender

    Parameters
    ----------

    pixelSizeScale : float
      Passed on as it is.

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QColrPaintGraphRenderer::beginRender(qreal pixelSizeScale, const
    #      QTransform &transform)
    self.uglySide.call(
        'ritual_ZN23QColrPaintGraphRenderer11beginRenderEdRK10QTransform',
        pixelSizeScale, self._valueOf(transform),
    )

  def endRender(self) -> QImage:
    """
    Calls Qt's 'QImage QColrPaintGraphRenderer::endRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolrpaintgraphrenderer.html#endRender

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QColrPaintGraphRenderer::endRender()
    address = self.uglySide.call(
        'ritual_ZN23QColrPaintGraphRenderer9endRenderEv',
    )
    from . import QImage
    return QImage._cuteOwning(address)

  @staticmethod
  def setConicalGradient(*__, **_) -> Never:
    """
    Qt's 'void QColrPaintGraphRenderer::setConicalGradient(QPointF center,
    qreal startAngle, qreal endAngle, QGradient::Spread spread, const
    QGradientStops &gradientStops)': names 'QGradientStops', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QColrPaintGraphRenderer.setConicalGradient' has no cute function "
        "yet. Qt's 'void "
        "QColrPaintGraphRenderer::setConicalGradient(QPointF center, qreal "
        "startAngle, qreal endAngle, QGradient::Spread spread, const "
        "QGradientStops &gradientStops)': names 'QGradientStops', which has "
        "no cute class yet.")

  @staticmethod
  def setLinearGradient(*__, **_) -> Never:
    """
    Qt's 'void QColrPaintGraphRenderer::setLinearGradient(QPointF p0, QPointF
    p1, QPointF p2, QGradient::Spread spread, const QGradientStops
    &gradientStops)': names 'QGradientStops', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QColrPaintGraphRenderer.setLinearGradient' has no cute function "
        "yet. Qt's 'void QColrPaintGraphRenderer::setLinearGradient(QPointF "
        "p0, QPointF p1, QPointF p2, QGradient::Spread spread, const "
        "QGradientStops &gradientStops)': names 'QGradientStops', which has "
        "no cute class yet.")

  @staticmethod
  def setRadialGradient(*__, **_) -> Never:
    """
    Qt's 'void QColrPaintGraphRenderer::setRadialGradient(QPointF c0, qreal
    r0, QPointF c1, qreal r1, QGradient::Spread spread, const QGradientStops
    &gradientStops)': names 'QGradientStops', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QColrPaintGraphRenderer.setRadialGradient' has no cute function "
        "yet. Qt's 'void QColrPaintGraphRenderer::setRadialGradient(QPointF "
        "c0, qreal r0, QPointF c1, qreal r1, QGradient::Spread spread, "
        "const QGradientStops &gradientStops)': names 'QGradientStops', "
        "which has no cute class yet.")
