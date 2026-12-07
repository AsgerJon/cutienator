"""
QQuickShapeCurveRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapecurverenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickShapeCurveRenderer to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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
from ..QtCore import Qt, QList
from . import QQuickAbstractPathRenderer, QQuickShapePath
from ..QtGui import QGradient
from ..QtQuick import QSGGradientCache

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQuickShapeGradient
  from ..QtGui import QColor, QPainterPath
  from ..QtQuick import QQuickItem, QQuickWindow, QSGNode, QSGTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QPainterPath = WAIT['QPainterPath']
  QQuickItem = WAIT['QQuickItem']
  QQuickShapeGradient = WAIT['QQuickShapeGradient']
  QQuickWindow = WAIT['QQuickWindow']
  QSGNode = WAIT['QSGNode']
  QSGTransform = WAIT['QSGTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShapeCurveRenderer(QQuickAbstractPathRenderer):
  """
  The cute side of Qt's QQuickShapeCurveRenderer: a plain Python object
  standing in front of one C++ QQuickShapeCurveRenderer.

  It is built on the cute 'QQuickAbstractPathRenderer', as Qt's
  QQuickShapeCurveRenderer is built on Qt's QQuickAbstractPathRenderer, and
  has everything that class has.

  C++ hands a QQuickShapeCurveRenderer around as a copy, so every C++
  QQuickShapeCurveRenderer behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickShapeCurveRenderer that has a ritual and that
  Python can call so far, 26 names in all: 'beginSync', 'setPath',
  'setStrokeColor', 'setStrokeWidth', 'setCosmeticStroke', 'setFillColor',
  'setFillRule', 'setJoinStyle', 'setCapStyle', 'setStrokeStyle',
  'setFillGradient', 'setStrokeGradient', 'setFillTextureProvider',
  'setFillTransform', 'endSync', 'setAsyncCallback', 'flags',
  'handleSceneChange', 'updateNode', 'setRootNode', 'clearNodeReferences',
  'debugVisualization', 'setDebugVisualization', 'setUpRunner',
  'maybeUpdateAsyncItem', 'processPath'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQuickShapeCurveRenderer
  that Python can read are attributes, 6 in all: 'm_item', 'm_rootNode',
  'm_paths', 'm_removedPaths', 'm_asyncCallback', 'm_asyncCallbackData'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickShapeCurveRenderer::~QQuickShapeCurveRenderer()': the
    destructor: Python removes its C++ QQuickShapeCurveRenderer by it, and
    has no other use for it.
  - Qt's 'NodeList QQuickShapeCurveRenderer::addFillNodes(const QQuadPath
    &path)': gives a list of 'QSGCurveAbstractNode', whose class has no
    rituals of that list, so its cute class makes no kind of list of it.
  - Qt's 'NodeList
    QQuickShapeCurveRenderer::addTriangulatingStrokerNodes(const QQuadPath
    &path, const QPen &pen)': gives a list of 'QSGCurveAbstractNode', whose
    class has no rituals of that list, so its cute class makes no kind of
    list of it.
  - Qt's 'NodeList QQuickShapeCurveRenderer::addCurveStrokeNodes(const
    QQuadPath &path, const QPen &pen)': gives a list of
    'QSGCurveAbstractNode', whose class has no rituals of that list, so its
    cute class makes no kind of list of it.
  - Qt's 'writes the data member void (*)(void *)
    QQuickShapeCurveRenderer::m_asyncCallback': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void *
    QQuickShapeCurveRenderer::m_asyncCallbackData': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickShapeCurveRenderer is created at the first use, not by
    'QQuickShapeCurveRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickShapeCurveRenderer back gives a copy the ritual
    made for Python, in a new cute QQuickShapeCurveRenderer.
  - Each name of Qt's QQuickShapeCurveRenderer that has no cute function yet,
    'addCurveStrokeNodes', 'addFillNodes', 'addTriangulatingStrokerNodes',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The enums Qt writes inside QQuickShapeCurveRenderer, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class DebugVisualizationOption(CuteNum):
    """
    The enum 'QQuickShapeCurveRenderer::DebugVisualizationOption' of Qt, with
    the 3 names Qt gives in it.
    """

    NoDebug = Kee[int](0)
    DebugCurves = Kee[int](1)
    DebugWireframe = Kee[int](2)

  class DirtyFlag(CuteNum):
    """
    The enum 'QQuickShapeCurveRenderer::DirtyFlag' of Qt, with the 4 names Qt
    gives in it.
    """

    PathDirty = Kee[int](1)
    FillDirty = Kee[int](2)
    StrokeDirty = Kee[int](4)
    UniformsDirty = Kee[int](8)

  #  The classes Qt writes inside QQuickShapeCurveRenderer, each a class in
  #  here as in C++.

  class PathData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickShapeCurveRenderer::PathData: a plain Python
    object standing in front of one C++ QQuickShapeCurveRenderer::PathData.

    C++ hands a QQuickShapeCurveRenderer::PathData around as a copy, so every
    C++ QQuickShapeCurveRenderer::PathData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QQuickShapeCurveRenderer::PathData that has a
    ritual and that Python can call so far, 2 names in all: 'isFillVisible',
    'isStrokeVisible'. It can be made from Python, in 2 ways; see '__init__'.
    The data members of Qt's QQuickShapeCurveRenderer::PathData that Python
    can read are attributes, 16 in all: 'gradientType', 'gradient',
    'strokeGradientType', 'strokeGradient', 'fillTransform', 'fillColor',
    'fillRule', 'pen', 'validPenWidth', 'm_dirty', 'pathHints',
    'originalPath', 'path', 'fillPath', 'currentRunner',
    'fillTextureProviderItem'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickShapeCurveRenderer::PathData::~PathData()': the destructor:
      Python removes its C++ QQuickShapeCurveRenderer::PathData by it, and
      has no other use for it.
    - Qt's 'reads the data member NodeList
      QQuickShapeCurveRenderer::PathData::fillNodes': a list of
      'QSGCurveAbstractNode', whose class has no rituals of that list, so its
      cute class makes no kind of list of it.
    - Qt's 'reads the data member NodeList
      QQuickShapeCurveRenderer::PathData::strokeNodes': a list of
      'QSGCurveAbstractNode', whose class has no rituals of that list, so its
      cute class makes no kind of list of it.

    What to expect
    --------------

    - The C++ QQuickShapeCurveRenderer::PathData is created at the first use,
      not by 'QQuickShapeCurveRenderer::PathData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickShapeCurveRenderer::PathData back gives a
      copy the ritual made for Python, in a new cute
      QQuickShapeCurveRenderer::PathData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickShapeCurveRenderer::PathData'

    #  Qt's '~QQuickShapeCurveRenderer::PathData()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickShapeCurveRenderer::PathData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN24QQuickShapeCurveRenderer8PathDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickShapeCurveRenderer::PathData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    gradientType = Field()
    gradient = Field()
    strokeGradientType = Field()
    strokeGradient = Field()
    fillTransform = Field()
    fillColor = Field()
    fillRule = Field()
    pen = Field()
    validPenWidth = Field()
    m_dirty = Field()
    pathHints = Field()
    originalPath = Field()
    path = Field()
    fillPath = Field()
    currentRunner = Field()
    fillTextureProviderItem = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @gradientType.GET
    def _getGradientType(self) -> QGradient.Type:
      """
      Reads Qt's data member 'QGradient::Type
      QQuickShapeCurveRenderer::PathData::gradientType'.
      """
      #  reads the data member QGradient::Type
      #      QQuickShapeCurveRenderer::PathData::gradientType
      return QGradient.Type(self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData12gradientType',
      ))

    @gradient.GET
    def _getGradient(self) -> QSGGradientCache.GradientDesc:
      """
      Reads Qt's data member 'QSGGradientCache::GradientDesc
      QQuickShapeCurveRenderer::PathData::gradient' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickShapeCurveRenderer::PathData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QSGGradientCache::GradientDesc
      #      QQuickShapeCurveRenderer::PathData::gradient
      address = self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData8gradient',
      )
      return QSGGradientCache.GradientDesc._cuteInside(address, self)

    @strokeGradientType.GET
    def _getStrokeGradientType(self) -> QGradient.Type:
      """
      Reads Qt's data member 'QGradient::Type
      QQuickShapeCurveRenderer::PathData::strokeGradientType'.
      """
      #  reads the data member QGradient::Type
      #      QQuickShapeCurveRenderer::PathData::strokeGradientType
      return QGradient.Type(self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData18strokeGradientTy'
          'pe',
      ))

    @strokeGradient.GET
    def _getStrokeGradient(self) -> QSGGradientCache.GradientDesc:
      """
      Reads Qt's data member 'QSGGradientCache::GradientDesc
      QQuickShapeCurveRenderer::PathData::strokeGradient' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuickShapeCurveRenderer::PathData. It keeps this object
      alive while it is held.
      """
      #  reads the data member QSGGradientCache::GradientDesc
      #      QQuickShapeCurveRenderer::PathData::strokeGradient
      address = self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData14strokeGradient',
      )
      return QSGGradientCache.GradientDesc._cuteInside(address, self)

    @fillTransform.GET
    def _getFillTransform(self) -> QSGTransform:
      """
      Reads Qt's data member 'QSGTransform
      QQuickShapeCurveRenderer::PathData::fillTransform' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuickShapeCurveRenderer::PathData. It keeps this object
      alive while it is held.
      """
      #  reads the data member QSGTransform
      #      QQuickShapeCurveRenderer::PathData::fillTransform
      address = self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData13fillTransform',
      )
      from ..QtQuick import QSGTransform
      return QSGTransform._cuteInside(address, self)

    @fillColor.GET
    def _getFillColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor
      QQuickShapeCurveRenderer::PathData::fillColor' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickShapeCurveRenderer::PathData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QColor
      #      QQuickShapeCurveRenderer::PathData::fillColor
      address = self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData9fillColor',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @fillRule.GET
    def _getFillRule(self) -> Qt.FillRule:
      """
      Reads Qt's data member 'Qt::FillRule
      QQuickShapeCurveRenderer::PathData::fillRule'.
      """
      #  reads the data member Qt::FillRule
      #      QQuickShapeCurveRenderer::PathData::fillRule
      return Qt.FillRule(self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData8fillRule',
      ))

    @pen.GET
    def _getPen(self) -> QPen:
      """
      Reads Qt's data member 'QPen QQuickShapeCurveRenderer::PathData::pen'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QQuickShapeCurveRenderer::PathData. It keeps
      this object alive while it is held.
      """
      #  reads the data member QPen QQuickShapeCurveRenderer::PathData::pen
      address = self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData3pen',
      )
      from ..QtGui import QPen
      return QPen._cuteInside(address, self)

    @validPenWidth.GET
    def _getValidPenWidth(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickShapeCurveRenderer::PathData::validPenWidth'.
      """
      #  reads the data member bool
      #      QQuickShapeCurveRenderer::PathData::validPenWidth
      return self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData13validPenWidth',
      )

    @m_dirty.GET
    def _getM_dirty(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickShapeCurveRenderer::PathData::m_dirty'.
      """
      #  reads the data member int
      #      QQuickShapeCurveRenderer::PathData::m_dirty
      return self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData7m_dirty',
      )

    @pathHints.GET
    def _getPathHints(self) -> QQuickShapePath.PathHints:
      """
      Reads Qt's data member 'QQuickShapePath::PathHints
      QQuickShapeCurveRenderer::PathData::pathHints'.
      """
      #  reads the data member QQuickShapePath::PathHints
      #      QQuickShapeCurveRenderer::PathData::pathHints
      return QQuickShapePath.PathHints(self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData9pathHints',
      ))

    @originalPath.GET
    def _getOriginalPath(self) -> QPainterPath:
      """
      Reads Qt's data member 'QPainterPath
      QQuickShapeCurveRenderer::PathData::originalPath' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuickShapeCurveRenderer::PathData. It keeps this object
      alive while it is held.
      """
      #  reads the data member QPainterPath
      #      QQuickShapeCurveRenderer::PathData::originalPath
      address = self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData12originalPath',
      )
      from ..QtGui import QPainterPath
      return QPainterPath._cuteInside(address, self)

    @path.GET
    def _getPath(self) -> QQuadPath:
      """
      Reads Qt's data member 'QQuadPath
      QQuickShapeCurveRenderer::PathData::path' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickShapeCurveRenderer::PathData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QQuadPath
      #      QQuickShapeCurveRenderer::PathData::path
      address = self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData4path',
      )
      from ..QtQuick import QQuadPath
      return QQuadPath._cuteInside(address, self)

    @fillPath.GET
    def _getFillPath(self) -> QQuadPath:
      """
      Reads Qt's data member 'QQuadPath
      QQuickShapeCurveRenderer::PathData::fillPath' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickShapeCurveRenderer::PathData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QQuadPath
      #      QQuickShapeCurveRenderer::PathData::fillPath
      address = self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData8fillPath',
      )
      from ..QtQuick import QQuadPath
      return QQuadPath._cuteInside(address, self)

    @currentRunner.GET
    def _getCurrentRunner(self) -> Optional[QQuickShapeCurveRunnable]:
      """
      Reads Qt's data member 'QQuickShapeCurveRunnable *
      QQuickShapeCurveRenderer::PathData::currentRunner'.
      """
      #  reads the data member QQuickShapeCurveRunnable *
      #      QQuickShapeCurveRenderer::PathData::currentRunner
      address = self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData13currentRunner',
      )
      from . import QQuickShapeCurveRunnable
      return QQuickShapeCurveRunnable._cuteAt(address)

    @fillTextureProviderItem.GET
    def _getFillTextureProviderItem(self) -> Optional[QQuickItem]:
      """
      Reads Qt's data member 'QQuickItem *
      QQuickShapeCurveRenderer::PathData::fillTextureProviderItem'.
      """
      #  reads the data member QQuickItem *
      #      QQuickShapeCurveRenderer::PathData::fillTextureProviderItem
      address = self.uglySide.call(
          'ritual_get_24QQuickShapeCurveRenderer8PathData23fillTextureProvi'
          'derItem',
      )
      from ..QtQuick import QQuickItem
      return QQuickItem._cuteAt(address)

    def isFillVisible(self) -> bool:
      """
      Calls Qt's 'bool QQuickShapeCurveRenderer::PathData::isFillVisible()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshapecurverenderer-pathdata.html
      """
      #  bool QQuickShapeCurveRenderer::PathData::isFillVisible() const
      return self.uglySide.call(
          'ritual_ZNK24QQuickShapeCurveRenderer8PathData13isFillVisibleEv',
      )

    def isStrokeVisible(self) -> bool:
      """
      Calls Qt's 'bool QQuickShapeCurveRenderer::PathData::isStrokeVisible()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshapecurverenderer-pathdata.html
      """
      #  bool QQuickShapeCurveRenderer::PathData::isStrokeVisible() const
      return self.uglySide.call(
          'ritual_ZNK24QQuickShapeCurveRenderer8PathData15isStrokeVisibleEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @gradientType.SET
    def _setGradientType(self, value: QGradient.Type) -> None:
      """
      Writes Qt's data member 'QGradient::Type
      QQuickShapeCurveRenderer::PathData::gradientType'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QGradient.Type):
        raise TypeException('gradientType', value, QGradient.Type)
      #  writes the data member QGradient::Type
      #      QQuickShapeCurveRenderer::PathData::gradientType
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData12gradientType',
          value.value,
      )

    @gradient.SET
    def _setGradient(self, value: QSGGradientCache.GradientDesc) -> None:
      """
      Writes Qt's data member 'QSGGradientCache::GradientDesc
      QQuickShapeCurveRenderer::PathData::gradient'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGGradientCache.GradientDesc):
        raise TypeException('gradient', value, QSGGradientCache.GradientDesc)
      #  writes the data member QSGGradientCache::GradientDesc
      #      QQuickShapeCurveRenderer::PathData::gradient
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData8gradient',
          self._valueOf(value),
      )

    @strokeGradientType.SET
    def _setStrokeGradientType(self, value: QGradient.Type) -> None:
      """
      Writes Qt's data member 'QGradient::Type
      QQuickShapeCurveRenderer::PathData::strokeGradientType'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QGradient.Type):
        raise TypeException('strokeGradientType', value, QGradient.Type)
      #  writes the data member QGradient::Type
      #      QQuickShapeCurveRenderer::PathData::strokeGradientType
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData18strokeGradientTy'
          'pe',
          value.value,
      )

    @strokeGradient.SET
    def _setStrokeGradient(
        self,
        value: QSGGradientCache.GradientDesc,
    ) -> None:
      """
      Writes Qt's data member 'QSGGradientCache::GradientDesc
      QQuickShapeCurveRenderer::PathData::strokeGradient'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGGradientCache.GradientDesc):
        raise TypeException(
            'strokeGradient', value, QSGGradientCache.GradientDesc)
      #  writes the data member QSGGradientCache::GradientDesc
      #      QQuickShapeCurveRenderer::PathData::strokeGradient
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData14strokeGradient',
          self._valueOf(value),
      )

    @fillTransform.SET
    def _setFillTransform(self, value: QSGTransform) -> None:
      """
      Writes Qt's data member 'QSGTransform
      QQuickShapeCurveRenderer::PathData::fillTransform'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtQuick import QSGTransform
      if not isinstance(value, QSGTransform):
        raise TypeException('fillTransform', value, QSGTransform)
      #  writes the data member QSGTransform
      #      QQuickShapeCurveRenderer::PathData::fillTransform
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData13fillTransform',
          self._valueOf(value),
      )

    @fillColor.SET
    def _setFillColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      QQuickShapeCurveRenderer::PathData::fillColor'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('fillColor', value, QColor)
      #  writes the data member QColor
      #      QQuickShapeCurveRenderer::PathData::fillColor
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData9fillColor',
          self._valueOf(value),
      )

    @fillRule.SET
    def _setFillRule(self, value: Qt.FillRule) -> None:
      """
      Writes Qt's data member 'Qt::FillRule
      QQuickShapeCurveRenderer::PathData::fillRule'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.FillRule):
        raise TypeException('fillRule', value, Qt.FillRule)
      #  writes the data member Qt::FillRule
      #      QQuickShapeCurveRenderer::PathData::fillRule
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData8fillRule',
          value.value,
      )

    @pen.SET
    def _setPen(self, value: QPen) -> None:
      """
      Writes Qt's data member 'QPen QQuickShapeCurveRenderer::PathData::pen'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QPen
      if not isinstance(value, QPen):
        raise TypeException('pen', value, QPen)
      #  writes the data member QPen QQuickShapeCurveRenderer::PathData::pen
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData3pen',
          self._valueOf(value),
      )

    @validPenWidth.SET
    def _setValidPenWidth(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickShapeCurveRenderer::PathData::validPenWidth'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('validPenWidth', value, bool)
      #  writes the data member bool
      #      QQuickShapeCurveRenderer::PathData::validPenWidth
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData13validPenWidth',
          value,
      )

    @m_dirty.SET
    def _setM_dirty(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickShapeCurveRenderer::PathData::m_dirty'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_dirty', value, int)
      #  writes the data member int
      #      QQuickShapeCurveRenderer::PathData::m_dirty
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData7m_dirty', value,
      )

    @pathHints.SET
    def _setPathHints(self, value: QQuickShapePath.PathHints) -> None:
      """
      Writes Qt's data member 'QQuickShapePath::PathHints
      QQuickShapeCurveRenderer::PathData::pathHints'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQuickShapePath.PathHints):
        raise TypeException('pathHints', value, QQuickShapePath.PathHints)
      #  writes the data member QQuickShapePath::PathHints
      #      QQuickShapeCurveRenderer::PathData::pathHints
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData9pathHints',
          value.value,
      )

    @originalPath.SET
    def _setOriginalPath(self, value: QPainterPath) -> None:
      """
      Writes Qt's data member 'QPainterPath
      QQuickShapeCurveRenderer::PathData::originalPath'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QPainterPath
      if not isinstance(value, QPainterPath):
        raise TypeException('originalPath', value, QPainterPath)
      #  writes the data member QPainterPath
      #      QQuickShapeCurveRenderer::PathData::originalPath
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData12originalPath',
          self._valueOf(value),
      )

    @path.SET
    def _setPath(self, value: QQuadPath) -> None:
      """
      Writes Qt's data member 'QQuadPath
      QQuickShapeCurveRenderer::PathData::path'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick import QQuadPath
      if not isinstance(value, QQuadPath):
        raise TypeException('path', value, QQuadPath)
      #  writes the data member QQuadPath
      #      QQuickShapeCurveRenderer::PathData::path
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData4path',
          self._valueOf(value),
      )

    @fillPath.SET
    def _setFillPath(self, value: QQuadPath) -> None:
      """
      Writes Qt's data member 'QQuadPath
      QQuickShapeCurveRenderer::PathData::fillPath'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick import QQuadPath
      if not isinstance(value, QQuadPath):
        raise TypeException('fillPath', value, QQuadPath)
      #  writes the data member QQuadPath
      #      QQuickShapeCurveRenderer::PathData::fillPath
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData8fillPath',
          self._valueOf(value),
      )

    @currentRunner.SET
    def _setCurrentRunner(self, value: QQuickShapeCurveRunnable) -> None:
      """
      Writes Qt's data member 'QQuickShapeCurveRunnable *
      QQuickShapeCurveRenderer::PathData::currentRunner'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QQuickShapeCurveRunnable
      if not isinstance(value, (QQuickShapeCurveRunnable, NoneType)):
        raise TypeException(
            'currentRunner', value, QQuickShapeCurveRunnable, NoneType)
      #  writes the data member QQuickShapeCurveRunnable *
      #      QQuickShapeCurveRenderer::PathData::currentRunner
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData13currentRunner',
          self._addressOf(value),
      )

    @fillTextureProviderItem.SET
    def _setFillTextureProviderItem(self, value: QQuickItem) -> None:
      """
      Writes Qt's data member 'QQuickItem *
      QQuickShapeCurveRenderer::PathData::fillTextureProviderItem'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtQuick import QQuickItem
      if not isinstance(value, (QQuickItem, NoneType)):
        raise TypeException(
            'fillTextureProviderItem', value, QQuickItem, NoneType)
      #  writes the data member QQuickItem *
      #      QQuickShapeCurveRenderer::PathData::fillTextureProviderItem
      self.uglySide.call(
          'ritual_set_24QQuickShapeCurveRenderer8PathData23fillTextureProvi'
          'derItem',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PathData:
      """
      Gives a new QQuickShapeCurveRenderer::PathData made by Qt's copy
      constructor: a C++ QQuickShapeCurveRenderer::PathData of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickShapeCurveRenderer.PathData(self)

    def __deepcopy__(self, memo: dict) -> PathData:
      """As '__copy__': C++ copies a QQuickShapeCurveRenderer::PathData whole."""
      return QQuickShapeCurveRenderer.PathData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickShapeCurveRenderer::PathData::PathData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshapecurverenderer-pathdata.html#PathData
      """
      #  QQuickShapeCurveRenderer::PathData::PathData()
      self._noteCreation(
          QQuickShapeCurveRenderer.PathData, lambda: Rituals.callFrom(
              'QtQuickShapes',
              'ritual_ZN24QQuickShapeCurveRenderer8PathDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickShapeCurveRenderer.PathData) -> None:
      """
      Notes what was given, for Qt's
      'QQuickShapeCurveRenderer::PathData::PathData(const
      QQuickShapeCurveRenderer::PathData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshapecurverenderer-pathdata.html#PathData

      Parameters
      ----------

      other : QQuickShapeCurveRenderer.PathData
        Passed on as a value: Qt reads the C++
        QQuickShapeCurveRenderer::PathData, which stays Python's own.
      """
      #  QQuickShapeCurveRenderer::PathData::PathData(const
      #      QQuickShapeCurveRenderer::PathData &other)
      self._noteCreation(
          QQuickShapeCurveRenderer.PathData, lambda: Rituals.callFrom(
              'QtQuickShapes',
              'ritual_ZN24QQuickShapeCurveRenderer8PathDataC1ERKS0_',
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

  #  Qt's 'QList<QQuickShapeCurveRenderer::PathData>': the list of
  #  QQuickShapeCurveRenderer::PathData, which 'QList[PathData]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QQuickShapeCurveRenderer::PathData.
  QList.createSpecialization(
      PathData, 'value',
      make='ritual_list_make_QQuickShapeCurveRenderer__PathData',
      add='ritual_list_add_QQuickShapeCurveRenderer__PathData',
      size='ritual_list_size_QQuickShapeCurveRenderer__PathData',
      at='ritual_list_at_QQuickShapeCurveRenderer__PathData',
      drop='ritual_list_drop_QQuickShapeCurveRenderer__PathData',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def debugVisualization() -> int:
    """
    Calls Qt's 'int QQuickShapeCurveRenderer::debugVisualization()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#debugVisualization
    """
    #  int QQuickShapeCurveRenderer::debugVisualization()
    return Rituals.callFrom(
        'QtQuickShapes',
        'ritual_ZN24QQuickShapeCurveRenderer18debugVisualizationEv',
    )

  @staticmethod
  @overload(int)
  def setDebugVisualization(options: int) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setDebugVisualization(int
    options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html

    Parameters
    ----------

    options : int
      Passed on as it is.
    """
    #  void QQuickShapeCurveRenderer::setDebugVisualization(int options)
    Rituals.callFrom(
        'QtQuickShapes',
        'ritual_ZN24QQuickShapeCurveRenderer21setDebugVisualizationEi',
        options,
    )

  @staticmethod
  @overload(PathData)
  @overload(NoneType)
  def processPath(pathData: Optional[PathData]) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::processPath(PathData
    *pathData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#processPath

    Parameters
    ----------

    pathData : Optional[PathData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeCurveRenderer::processPath(PathData *pathData)
    Rituals.callFrom(
        'QtQuickShapes',
        'ritual_ZN24QQuickShapeCurveRenderer11processPathEPNS_8PathDataE',
        CuteMixin._addressOf(pathData),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapeCurveRenderer'

  #  What C++ makes a QQuickShapeCurveRenderer of, unasked, where a
  #  QQuickShapeCurveRenderer is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQuickShapeCurveRenderer is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQuickItem',)

  #  A C++ QQuickShapeCurveRenderer Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickShapeCurveRenderer'

  #  Qt's '~QQuickShapeCurveRenderer()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickShapeCurveRenderer behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QQuickShapeCurveRendererD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickShapeCurveRenderer, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_item = Field()
  m_rootNode = Field()
  m_paths = Field()
  m_removedPaths = Field()
  m_asyncCallback = Field()
  m_asyncCallbackData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.GET
  def _getM_item(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickShapeCurveRenderer::m_item'.
    """
    #  reads the data member QQuickItem * QQuickShapeCurveRenderer::m_item
    address = self.uglySide.call(
        'ritual_get_24QQuickShapeCurveRenderer6m_item',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_rootNode.GET
  def _getM_rootNode(self) -> Optional[QSGNode]:
    """
    Reads Qt's data member 'QSGNode * QQuickShapeCurveRenderer::m_rootNode'.
    """
    #  reads the data member QSGNode * QQuickShapeCurveRenderer::m_rootNode
    address = self.uglySide.call(
        'ritual_get_24QQuickShapeCurveRenderer10m_rootNode',
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)

  @m_paths.GET
  def _getM_paths(self) -> QList[PathData]:
    """
    Reads Qt's data member 'QList<QQuickShapeCurveRenderer::PathData>
    QQuickShapeCurveRenderer::m_paths' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickShapeCurveRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<PathData>
    #      QQuickShapeCurveRenderer::m_paths
    address = self.uglySide.call(
        'ritual_get_24QQuickShapeCurveRenderer7m_paths',
    )
    return QList[QQuickShapeCurveRenderer.PathData]._cuteInside(address, self)

  @m_removedPaths.GET
  def _getM_removedPaths(self) -> QList[PathData]:
    """
    Reads Qt's data member 'QList<QQuickShapeCurveRenderer::PathData>
    QQuickShapeCurveRenderer::m_removedPaths' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickShapeCurveRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<PathData>
    #      QQuickShapeCurveRenderer::m_removedPaths
    address = self.uglySide.call(
        'ritual_get_24QQuickShapeCurveRenderer14m_removedPaths',
    )
    return QList[QQuickShapeCurveRenderer.PathData]._cuteInside(address, self)

  @m_asyncCallback.GET
  def _getM_asyncCallback(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(void *)
    QQuickShapeCurveRenderer::m_asyncCallback'.
    """
    #  reads the data member void (*)(void *)
    #      QQuickShapeCurveRenderer::m_asyncCallback
    return self.uglySide.call(
        'ritual_get_24QQuickShapeCurveRenderer15m_asyncCallback',
    )

  @m_asyncCallbackData.GET
  def _getM_asyncCallbackData(self) -> Optional[int]:
    """
    Reads Qt's data member 'void *
    QQuickShapeCurveRenderer::m_asyncCallbackData'.
    """
    #  reads the data member void *
    #      QQuickShapeCurveRenderer::m_asyncCallbackData
    return self.uglySide.call(
        'ritual_get_24QQuickShapeCurveRenderer19m_asyncCallbackData',
    )

  def flags(self) -> QQuickAbstractPathRenderer.Flags:
    """
    Calls Qt's 'Flags QQuickShapeCurveRenderer::flags() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#flags

    Returns
    -------

    QQuickAbstractPathRenderer.Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QQuickShapeCurveRenderer::flags() const
    ritual = 'ritual_ZNK24QQuickShapeCurveRenderer5flagsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK24QQuickShapeCurveRenderer5flagsEv'
    return QQuickAbstractPathRenderer.Flags(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.SET
  def _setM_item(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickShapeCurveRenderer::m_item'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_item', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickShapeCurveRenderer::m_item
    self.uglySide.call(
        'ritual_set_24QQuickShapeCurveRenderer6m_item',
        self._addressOf(value),
    )

  @m_rootNode.SET
  def _setM_rootNode(self, value: QSGNode) -> None:
    """
    Writes Qt's data member 'QSGNode * QQuickShapeCurveRenderer::m_rootNode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QSGNode
    if not isinstance(value, (QSGNode, NoneType)):
      raise TypeException('m_rootNode', value, QSGNode, NoneType)
    #  writes the data member QSGNode * QQuickShapeCurveRenderer::m_rootNode
    self.uglySide.call(
        'ritual_set_24QQuickShapeCurveRenderer10m_rootNode',
        self._addressOf(value, 'QSGNode'),
    )

  @m_paths.SET
  def _setM_paths(self, value: QList[PathData]) -> None:
    """
    Writes Qt's data member 'QList<QQuickShapeCurveRenderer::PathData>
    QQuickShapeCurveRenderer::m_paths'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickShapeCurveRenderer.PathData](value)
    if not isinstance(value, QList[QQuickShapeCurveRenderer.PathData]):
      raise TypeException(
          'm_paths', value, QList[QQuickShapeCurveRenderer.PathData])
    #  writes the data member QList<PathData>
    #      QQuickShapeCurveRenderer::m_paths
    self.uglySide.call(
        'ritual_set_24QQuickShapeCurveRenderer7m_paths',
        self._valueOf(value),
    )

  @m_removedPaths.SET
  def _setM_removedPaths(self, value: QList[PathData]) -> None:
    """
    Writes Qt's data member 'QList<QQuickShapeCurveRenderer::PathData>
    QQuickShapeCurveRenderer::m_removedPaths'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickShapeCurveRenderer.PathData](value)
    if not isinstance(value, QList[QQuickShapeCurveRenderer.PathData]):
      raise TypeException(
          'm_removedPaths', value, QList[QQuickShapeCurveRenderer.PathData])
    #  writes the data member QList<PathData>
    #      QQuickShapeCurveRenderer::m_removedPaths
    self.uglySide.call(
        'ritual_set_24QQuickShapeCurveRenderer14m_removedPaths',
        self._valueOf(value),
    )

  @overload(int, QPainterPath)
  @overload(int, QPainterPath, QQuickShapePath.PathHints)
  def setPath(
      self,
      index: int,
      path: QPainterPath,
      pathHints: QQuickShapePath.PathHints = QQuickShapePath.PathHints(),
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setPath(int index, const
    QPainterPath &path, QQuickShapePath::PathHints pathHints)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setPath

    Parameters
    ----------

    index : int
      Passed on as it is.

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    pathHints : QQuickShapePath.PathHints
      Passed on as its number. May be left out, as in Qt: it is then
      QQuickShapePath.PathHints().
    """
    #  void QQuickShapeCurveRenderer::setPath(int index, const QPainterPath
    #      &path, QQuickShapePath::PathHints pathHints)
    ritual = (
        'ritual_ZN24QQuickShapeCurveRenderer7setPathEiRK12QPainterPath6QFla'
        'gsIN15QQuickShapePath8PathHintEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickShapeCurveRenderer7setPathEiRK12QPainterPat'
          'h6QFlagsIN15QQuickShapePath8PathHintEE')
    self.uglySide.call(ritual, index, self._valueOf(path), pathHints.value)

  @overload(int, QColor)
  def setStrokeColor(self, index: int, color: QColor) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setStrokeColor(int index,
    const QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setStrokeColor

    Parameters
    ----------

    index : int
      Passed on as it is.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickShapeCurveRenderer::setStrokeColor(int index, const QColor
    #      &color)
    ritual = 'ritual_ZN24QQuickShapeCurveRenderer14setStrokeColorEiRK6QColor'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickShapeCurveRenderer14setStrokeColorEiRK6QCol'
          'or')
    self.uglySide.call(ritual, index, self._valueOf(color))

  @overload(int, float)
  def setStrokeWidth(self, index: int, w: float) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setStrokeWidth(int index,
    qreal w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setStrokeWidth

    Parameters
    ----------

    index : int
      Passed on as it is.

    w : float
      Passed on as it is.
    """
    #  void QQuickShapeCurveRenderer::setStrokeWidth(int index, qreal w)
    ritual = 'ritual_ZN24QQuickShapeCurveRenderer14setStrokeWidthEid'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuickShapeCurveRenderer14setStrokeWidthEid'
    self.uglySide.call(ritual, index, w)

  @overload(int, bool)
  def setCosmeticStroke(self, index: int, c: bool) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setCosmeticStroke(int index,
    bool c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setCosmeticStroke

    Parameters
    ----------

    index : int
      Passed on as it is.

    c : bool
      Passed on as it is.
    """
    #  void QQuickShapeCurveRenderer::setCosmeticStroke(int index, bool c)
    ritual = 'ritual_ZN24QQuickShapeCurveRenderer17setCosmeticStrokeEib'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickShapeCurveRenderer17setCosmeticStrokeEib')
    self.uglySide.call(ritual, index, c)

  @overload(int, QColor)
  def setFillColor(self, index: int, color: QColor) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setFillColor(int index, const
    QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setFillColor

    Parameters
    ----------

    index : int
      Passed on as it is.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickShapeCurveRenderer::setFillColor(int index, const QColor
    #      &color)
    ritual = 'ritual_ZN24QQuickShapeCurveRenderer12setFillColorEiRK6QColor'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickShapeCurveRenderer12setFillColorEiRK6QColor')
    self.uglySide.call(ritual, index, self._valueOf(color))

  @overload(int, QQuickShapePath.FillRule)
  def setFillRule(
      self,
      index: int,
      fillRule: QQuickShapePath.FillRule,
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setFillRule(int index,
    QQuickShapePath::FillRule fillRule)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setFillRule

    Parameters
    ----------

    index : int
      Passed on as it is.

    fillRule : QQuickShapePath.FillRule
      Passed on as its number.
    """
    #  void QQuickShapeCurveRenderer::setFillRule(int index,
    #      QQuickShapePath::FillRule fillRule)
    ritual = (
        'ritual_ZN24QQuickShapeCurveRenderer11setFillRuleEiN15QQuickShapePa'
        'th8FillRuleE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickShapeCurveRenderer11setFillRuleEiN15QQuickS'
          'hapePath8FillRuleE')
    self.uglySide.call(ritual, index, fillRule.value)

  @overload(int, QQuickShapePath.JoinStyle, int)
  def setJoinStyle(
      self,
      index: int,
      joinStyle: QQuickShapePath.JoinStyle,
      miterLimit: int,
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setJoinStyle(int index,
    QQuickShapePath::JoinStyle joinStyle, int miterLimit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setJoinStyle

    Parameters
    ----------

    index : int
      Passed on as it is.

    joinStyle : QQuickShapePath.JoinStyle
      Passed on as its number.

    miterLimit : int
      Passed on as it is.
    """
    #  void QQuickShapeCurveRenderer::setJoinStyle(int index,
    #      QQuickShapePath::JoinStyle joinStyle, int miterLimit)
    ritual = (
        'ritual_ZN24QQuickShapeCurveRenderer12setJoinStyleEiN15QQuickShapeP'
        'ath9JoinStyleEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickShapeCurveRenderer12setJoinStyleEiN15QQuick'
          'ShapePath9JoinStyleEi')
    self.uglySide.call(ritual, index, joinStyle.value, miterLimit)

  @overload(int, QQuickShapePath.CapStyle)
  def setCapStyle(
      self,
      index: int,
      capStyle: QQuickShapePath.CapStyle,
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setCapStyle(int index,
    QQuickShapePath::CapStyle capStyle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setCapStyle

    Parameters
    ----------

    index : int
      Passed on as it is.

    capStyle : QQuickShapePath.CapStyle
      Passed on as its number.
    """
    #  void QQuickShapeCurveRenderer::setCapStyle(int index,
    #      QQuickShapePath::CapStyle capStyle)
    ritual = (
        'ritual_ZN24QQuickShapeCurveRenderer11setCapStyleEiN15QQuickShapePa'
        'th8CapStyleE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickShapeCurveRenderer11setCapStyleEiN15QQuickS'
          'hapePath8CapStyleE')
    self.uglySide.call(ritual, index, capStyle.value)

  @overload(int, QQuickShapePath.StrokeStyle, float, QList[float])
  def setStrokeStyle(
      self,
      index: int,
      strokeStyle: QQuickShapePath.StrokeStyle,
      dashOffset: float,
      dashPattern: QList[float],
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setStrokeStyle(int index,
    QQuickShapePath::StrokeStyle strokeStyle, qreal dashOffset, const
    QList<qreal> &dashPattern)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setStrokeStyle

    Parameters
    ----------

    index : int
      Passed on as it is.

    strokeStyle : QQuickShapePath.StrokeStyle
      Passed on as its number.

    dashOffset : float
      Passed on as it is.

    dashPattern : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickShapeCurveRenderer::setStrokeStyle(int index,
    #      QQuickShapePath::StrokeStyle strokeStyle, qreal dashOffset, const
    #      QList<qreal> &dashPattern)
    ritual = (
        'ritual_ZN24QQuickShapeCurveRenderer14setStrokeStyleEiN15QQuickShap'
        'ePath11StrokeStyleEdRK5QListIdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickShapeCurveRenderer14setStrokeStyleEiN15QQui'
          'ckShapePath11StrokeStyleEdRK5QListIdE')
    self.uglySide.call(
        ritual,
        index, strokeStyle.value, dashOffset, self._valueOf(dashPattern),
    )

  @overload(int, QQuickShapeGradient)
  @overload(int, NoneType)
  def setFillGradient(
      self,
      index: int,
      gradient: Optional[QQuickShapeGradient],
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setFillGradient(int index,
    QQuickShapeGradient *gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setFillGradient

    Parameters
    ----------

    index : int
      Passed on as it is.

    gradient : Optional[QQuickShapeGradient]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeCurveRenderer::setFillGradient(int index,
    #      QQuickShapeGradient *gradient)
    ritual = (
        'ritual_ZN24QQuickShapeCurveRenderer15setFillGradientEiP19QQuickSha'
        'peGradient')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickShapeCurveRenderer15setFillGradientEiP19QQu'
          'ickShapeGradient')
    self.uglySide.call(ritual, index, self._addressOf(gradient))

  @overload(int, QQuickShapeGradient)
  @overload(int, NoneType)
  def setStrokeGradient(
      self,
      index: int,
      gradient: Optional[QQuickShapeGradient],
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setStrokeGradient(int index,
    QQuickShapeGradient *gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setStrokeGradient

    Parameters
    ----------

    index : int
      Passed on as it is.

    gradient : Optional[QQuickShapeGradient]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeCurveRenderer::setStrokeGradient(int index,
    #      QQuickShapeGradient *gradient)
    ritual = (
        'ritual_ZN24QQuickShapeCurveRenderer17setStrokeGradientEiP19QQuickS'
        'hapeGradient')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickShapeCurveRenderer17setStrokeGradientEiP19Q'
          'QuickShapeGradient')
    self.uglySide.call(ritual, index, self._addressOf(gradient))

  @overload(int, QQuickItem)
  @overload(int, NoneType)
  def setFillTextureProvider(
      self,
      index: int,
      textureProviderItem: Optional[QQuickItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setFillTextureProvider(int
    index, QQuickItem *textureProviderItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    textureProviderItem : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeCurveRenderer::setFillTextureProvider(int index,
    #      QQuickItem *textureProviderItem)
    ritual = (
        'ritual_ZN24QQuickShapeCurveRenderer22setFillTextureProviderEiP10QQ'
        'uickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickShapeCurveRenderer22setFillTextureProviderE'
          'iP10QQuickItem')
    self.uglySide.call(ritual, index, self._addressOf(textureProviderItem))

  @overload(int, QSGTransform)
  def setFillTransform(self, index: int, transform: QSGTransform) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setFillTransform(int index,
    const QSGTransform &transform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setFillTransform

    Parameters
    ----------

    index : int
      Passed on as it is.

    transform : QSGTransform
      Passed on as a value: Qt reads the C++ QSGTransform, which stays
      Python's own.
    """
    #  void QQuickShapeCurveRenderer::setFillTransform(int index, const
    #      QSGTransform &transform)
    ritual = (
        'ritual_ZN24QQuickShapeCurveRenderer16setFillTransformEiRK12QSGTran'
        'sform')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickShapeCurveRenderer16setFillTransformEiRK12Q'
          'SGTransform')
    self.uglySide.call(ritual, index, self._valueOf(transform))

  @overload(int, object)
  @overload(NoneType, object)
  def setAsyncCallback(self, a0: Optional[int], data: object) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setAsyncCallback(void (*)(void
    *) a0, void *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setAsyncCallback

    Parameters
    ----------

    a0 : Optional[int]
      The address of a 'void (*)(void *)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQuickShapeCurveRenderer::setAsyncCallback(void (*)(void *) a0,
    #      void *a1)
    data = self._memoryOf(data, None, True)
    ritual = (
        'ritual_ZN24QQuickShapeCurveRenderer16setAsyncCallbackEPFvPvES0_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickShapeCurveRenderer16setAsyncCallbackEPFvPvE'
          'S0_')
    self.uglySide.call(ritual, a0, data[0])

  @overload(QSGNode)
  @overload(NoneType)
  def setRootNode(self, node: Optional[QSGNode]) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setRootNode(QSGNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setRootNode

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeCurveRenderer::setRootNode(QSGNode *node)
    self.uglySide.call(
        'ritual_ZN24QQuickShapeCurveRenderer11setRootNodeEP7QSGNode',
        self._addressOf(node, 'QSGNode'),
    )

  @overload(PathData)
  @overload(NoneType)
  def setUpRunner(self, pathData: Optional[PathData]) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::setUpRunner(PathData
    *pathData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#setUpRunner

    Parameters
    ----------

    pathData : Optional[PathData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeCurveRenderer::setUpRunner(PathData *pathData)
    self.uglySide.call(
        'ritual_ZN24QQuickShapeCurveRenderer11setUpRunnerEPNS_8PathDataE',
        self._addressOf(pathData),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickShapeCurveRenderer:
    """
    Gives a new QQuickShapeCurveRenderer made by Qt's copy constructor: a C++
    QQuickShapeCurveRenderer of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickShapeCurveRenderer(self)

  def __deepcopy__(self, memo: dict) -> QQuickShapeCurveRenderer:
    """As '__copy__': C++ copies a QQuickShapeCurveRenderer whole."""
    return QQuickShapeCurveRenderer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, item: Optional[QQuickItem]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShapeCurveRenderer::QQuickShapeCurveRenderer(QQuickItem *item)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickShapeCurveRenderer::QQuickShapeCurveRenderer(QQuickItem *item)
    self._noteCreation(QQuickShapeCurveRenderer, lambda: Rituals.callFrom(
        'QtQuickShapes',
        'ritual_ZN24QQuickShapeCurveRendererC1EP10QQuickItem',
        self._addressOf(item),
    ))

  @overload(THIS)
  def __init__(self, other: QQuickShapeCurveRenderer) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShapeCurveRenderer::QQuickShapeCurveRenderer(const
    QQuickShapeCurveRenderer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html

    Parameters
    ----------

    other : QQuickShapeCurveRenderer
      Passed on as a value: Qt reads the C++ QQuickShapeCurveRenderer, which
      stays Python's own.
    """
    #  QQuickShapeCurveRenderer::QQuickShapeCurveRenderer(const
    #      QQuickShapeCurveRenderer &other)
    self._noteCreation(QQuickShapeCurveRenderer, lambda: Rituals.callFrom(
        'QtQuickShapes', 'ritual_ZN24QQuickShapeCurveRendererC1ERKS_',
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

  @overload(int)
  def beginSync(self, totalCount: int) -> bool:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::beginSync(int totalCount, bool
    *countChanged)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#beginSync

    Parameters
    ----------

    totalCount : int
      Passed on as it is.

    Returns
    -------

    bool
      What Qt left in 'countChanged', in that order.
    """
    #  void QQuickShapeCurveRenderer::beginSync(int totalCount, bool
    #      *countChanged)
    countChanged = ctypes.c_bool()
    ritual = 'ritual_ZN24QQuickShapeCurveRenderer9beginSyncEiPb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuickShapeCurveRenderer9beginSyncEiPb'
    self.uglySide.call(ritual, totalCount, ctypes.addressof(countChanged))
    return countChanged.value

  @overload(bool)
  def endSync(self, async_: bool) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::endSync(bool async)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#endSync

    Parameters
    ----------

    async_ : bool
      Passed on as it is.
    """
    #  void QQuickShapeCurveRenderer::endSync(bool async)
    ritual = 'ritual_ZN24QQuickShapeCurveRenderer7endSyncEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuickShapeCurveRenderer7endSyncEb'
    self.uglySide.call(ritual, async_)

  @overload(QQuickWindow)
  @overload(NoneType)
  def handleSceneChange(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::handleSceneChange(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#handleSceneChange

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeCurveRenderer::handleSceneChange(QQuickWindow *window)
    ritual = (
        'ritual_ZN24QQuickShapeCurveRenderer17handleSceneChangeEP12QQuickWi'
        'ndow')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickShapeCurveRenderer17handleSceneChangeEP12QQ'
          'uickWindow')
    self.uglySide.call(ritual, self._addressOf(window))

  def updateNode(self) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::updateNode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#updateNode
    """
    #  void QQuickShapeCurveRenderer::updateNode()
    ritual = 'ritual_ZN24QQuickShapeCurveRenderer10updateNodeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuickShapeCurveRenderer10updateNodeEv'
    self.uglySide.call(ritual)

  def clearNodeReferences(self) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::clearNodeReferences()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#clearNodeReferences
    """
    #  void QQuickShapeCurveRenderer::clearNodeReferences()
    self.uglySide.call(
        'ritual_ZN24QQuickShapeCurveRenderer19clearNodeReferencesEv',
    )

  def maybeUpdateAsyncItem(self) -> None:
    """
    Calls Qt's 'void QQuickShapeCurveRenderer::maybeUpdateAsyncItem()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapecurverenderer.html#maybeUpdateAsyncItem
    """
    #  void QQuickShapeCurveRenderer::maybeUpdateAsyncItem()
    self.uglySide.call(
        'ritual_ZN24QQuickShapeCurveRenderer20maybeUpdateAsyncItemEv',
    )

  @staticmethod
  def addCurveStrokeNodes(*__, **_) -> Never:
    """
    Qt's 'NodeList QQuickShapeCurveRenderer::addCurveStrokeNodes(const
    QQuadPath &path, const QPen &pen)': gives a list of
    'QSGCurveAbstractNode', whose class has no rituals of that list, so its
    cute class makes no kind of list of it.
    """
    raise NotImplementedError(
        "'QQuickShapeCurveRenderer.addCurveStrokeNodes' has no cute "
        "function yet. Qt's 'NodeList "
        "QQuickShapeCurveRenderer::addCurveStrokeNodes(const QQuadPath "
        "&path, const QPen &pen)': gives a list of 'QSGCurveAbstractNode', "
        "whose class has no rituals of that list, so its cute class makes "
        "no kind of list of it.")

  @staticmethod
  def addFillNodes(*__, **_) -> Never:
    """
    Qt's 'NodeList QQuickShapeCurveRenderer::addFillNodes(const QQuadPath
    &path)': gives a list of 'QSGCurveAbstractNode', whose class has no
    rituals of that list, so its cute class makes no kind of list of it.
    """
    raise NotImplementedError(
        "'QQuickShapeCurveRenderer.addFillNodes' has no cute function yet. "
        "Qt's 'NodeList QQuickShapeCurveRenderer::addFillNodes(const "
        "QQuadPath &path)': gives a list of 'QSGCurveAbstractNode', whose "
        "class has no rituals of that list, so its cute class makes no kind "
        "of list of it.")

  @staticmethod
  def addTriangulatingStrokerNodes(*__, **_) -> Never:
    """
    Qt's 'NodeList
    QQuickShapeCurveRenderer::addTriangulatingStrokerNodes(const QQuadPath
    &path, const QPen &pen)': gives a list of 'QSGCurveAbstractNode', whose
    class has no rituals of that list, so its cute class makes no kind of
    list of it.
    """
    raise NotImplementedError(
        "'QQuickShapeCurveRenderer.addTriangulatingStrokerNodes' has no "
        "cute function yet. Qt's 'NodeList "
        "QQuickShapeCurveRenderer::addTriangulatingStrokerNodes(const "
        "QQuadPath &path, const QPen &pen)': gives a list of "
        "'QSGCurveAbstractNode', whose class has no rituals of that list, "
        "so its cute class makes no kind of list of it.")
