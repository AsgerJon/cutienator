"""
QQuickShapeGenericRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapegenericrenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickShapeGenericRenderer to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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
from ..QtQuick import QSGGeometry, QSGGradientCache, QSGRendererInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QSize
  from . import QQuickShapeGenericNode, QQuickShapeGenericStrokeFillNode
  from . import QQuickShapeGradient
  from ..QtGui import QColor, QPainterPath, QPen
  from ..QtQuick import QQuickItem, QQuickWindow, QSGTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QPainterPath = WAIT['QPainterPath']
  QPen = WAIT['QPen']
  QQuickItem = WAIT['QQuickItem']
  QQuickShapeGenericNode = WAIT['QQuickShapeGenericNode']
  QQuickShapeGenericStrokeFillNode = WAIT['QQuickShapeGenericStrokeFillNode']
  QQuickShapeGradient = WAIT['QQuickShapeGradient']
  QQuickWindow = WAIT['QQuickWindow']
  QSGTransform = WAIT['QSGTransform']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShapeGenericRenderer(QQuickAbstractPathRenderer):
  """
  The cute side of Qt's QQuickShapeGenericRenderer: a plain Python object
  standing in front of one C++ QQuickShapeGenericRenderer.

  It is built on the cute 'QQuickAbstractPathRenderer', as Qt's
  QQuickShapeGenericRenderer is built on Qt's QQuickAbstractPathRenderer, and
  has everything that class has.

  C++ hands a QQuickShapeGenericRenderer around as a copy, so every C++
  QQuickShapeGenericRenderer behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuickShapeGenericRenderer that has a ritual and
  that Python can call so far, 27 names in all: 'beginSync', 'setPath',
  'setStrokeColor', 'setStrokeWidth', 'setCosmeticStroke', 'setFillColor',
  'setFillRule', 'setJoinStyle', 'setCapStyle', 'setStrokeStyle',
  'setFillGradient', 'setStrokeGradient', 'setFillTextureProvider',
  'setFillTransform', 'setTriangulationScale', 'endSync', 'setAsyncCallback',
  'flags', 'handleSceneChange', 'updateNode', 'setRootNode',
  'triangulateFill', 'triangulateStroke', 'maybeUpdateAsyncItem',
  'updateShadowDataInNode', 'updateFillNode', 'updateStrokeNode'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QQuickShapeGenericRenderer that Python
  can read are attributes, 9 in all: 'm_item', 'm_api', 'm_rootNode', 'm_sp',
  'm_accDirty', 'm_asyncCallback', 'm_asyncCallbackData',
  'm_rhiBackendInitialized', 'm_supportsElementIndexUint'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickShapeGenericRenderer::~QQuickShapeGenericRenderer()': the
    destructor: Python removes its C++ QQuickShapeGenericRenderer by it, and
    has no other use for it.
  - Qt's 'writes the data member void (*)(void *)
    QQuickShapeGenericRenderer::m_asyncCallback': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void *
    QQuickShapeGenericRenderer::m_asyncCallbackData': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 30 functions Qt declares: 2 leans on 'QQuickShapeGenericRenderer.

  What to expect
  --------------

  - The C++ QQuickShapeGenericRenderer is created at the first use, not by
    'QQuickShapeGenericRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickShapeGenericRenderer back gives a copy the
    ritual made for Python, in a new cute QQuickShapeGenericRenderer.
  - Each name of Qt's QQuickShapeGenericRenderer that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The enums Qt writes inside QQuickShapeGenericRenderer, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Dirty(CuteNum):
    """
    The enum 'QQuickShapeGenericRenderer::Dirty' of Qt, with the 8 names Qt
    gives in it.
    """

    DirtyFillGeom = Kee[int](1)
    DirtyStrokeGeom = Kee[int](2)
    DirtyColor = Kee[int](4)
    DirtyFillGradient = Kee[int](8)
    DirtyFillTransform = Kee[int](16)
    DirtyFillTexture = Kee[int](32)
    DirtyList = Kee[int](64)
    DirtyStrokeGradient = Kee[int](128)

  #  The classes Qt writes inside QQuickShapeGenericRenderer, each a class in
  #  here as in C++.

  class Color4ub(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickShapeGenericRenderer::Color4ub: a plain
    Python object standing in front of one C++
    QQuickShapeGenericRenderer::Color4ub.

    C++ hands a QQuickShapeGenericRenderer::Color4ub around as a copy, so
    every C++ QQuickShapeGenericRenderer::Color4ub behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickShapeGenericRenderer::Color4ub yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickShapeGenericRenderer::Color4ub that Python can read are attributes,
    4 in all: 'r', 'g', 'b', 'a'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickShapeGenericRenderer::Color4ub::~Color4ub()': the
      destructor: Python removes its C++ QQuickShapeGenericRenderer::Color4ub
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQuickShapeGenericRenderer::Color4ub is created at the first
      use, not by 'QQuickShapeGenericRenderer::Color4ub(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickShapeGenericRenderer::Color4ub back gives a
      copy the ritual made for Python, in a new cute
      QQuickShapeGenericRenderer::Color4ub.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickShapeGenericRenderer::Color4ub'

    #  Qt's '~QQuickShapeGenericRenderer::Color4ub()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QQuickShapeGenericRenderer::Color4ub behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN26QQuickShapeGenericRenderer8Color4ubD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickShapeGenericRenderer::Color4ub, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    r = Field()
    g = Field()
    b = Field()
    a = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @r.GET
    def _getR(self) -> int:
      """
      Reads Qt's data member 'unsigned char
      QQuickShapeGenericRenderer::Color4ub::r'.
      """
      #  reads the data member unsigned char
      #      QQuickShapeGenericRenderer::Color4ub::r
      return self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer8Color4ub1r',
      )

    @g.GET
    def _getG(self) -> int:
      """
      Reads Qt's data member 'unsigned char
      QQuickShapeGenericRenderer::Color4ub::g'.
      """
      #  reads the data member unsigned char
      #      QQuickShapeGenericRenderer::Color4ub::g
      return self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer8Color4ub1g',
      )

    @b.GET
    def _getB(self) -> int:
      """
      Reads Qt's data member 'unsigned char
      QQuickShapeGenericRenderer::Color4ub::b'.
      """
      #  reads the data member unsigned char
      #      QQuickShapeGenericRenderer::Color4ub::b
      return self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer8Color4ub1b',
      )

    @a.GET
    def _getA(self) -> int:
      """
      Reads Qt's data member 'unsigned char
      QQuickShapeGenericRenderer::Color4ub::a'.
      """
      #  reads the data member unsigned char
      #      QQuickShapeGenericRenderer::Color4ub::a
      return self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer8Color4ub1a',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @r.SET
    def _setR(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned char
      QQuickShapeGenericRenderer::Color4ub::r'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('r', value, int)
      #  writes the data member unsigned char
      #      QQuickShapeGenericRenderer::Color4ub::r
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer8Color4ub1r', value,
      )

    @g.SET
    def _setG(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned char
      QQuickShapeGenericRenderer::Color4ub::g'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('g', value, int)
      #  writes the data member unsigned char
      #      QQuickShapeGenericRenderer::Color4ub::g
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer8Color4ub1g', value,
      )

    @b.SET
    def _setB(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned char
      QQuickShapeGenericRenderer::Color4ub::b'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('b', value, int)
      #  writes the data member unsigned char
      #      QQuickShapeGenericRenderer::Color4ub::b
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer8Color4ub1b', value,
      )

    @a.SET
    def _setA(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned char
      QQuickShapeGenericRenderer::Color4ub::a'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('a', value, int)
      #  writes the data member unsigned char
      #      QQuickShapeGenericRenderer::Color4ub::a
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer8Color4ub1a', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Color4ub:
      """
      Gives a new QQuickShapeGenericRenderer::Color4ub made by Qt's copy
      constructor: a C++ QQuickShapeGenericRenderer::Color4ub of its own,
      which Python owns, holding what this one holds.
      """
      return QQuickShapeGenericRenderer.Color4ub(self)

    def __deepcopy__(self, memo: dict) -> Color4ub:
      """As '__copy__': C++ copies a QQuickShapeGenericRenderer::Color4ub whole."""
      return QQuickShapeGenericRenderer.Color4ub(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickShapeGenericRenderer::Color4ub::Color4ub()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshapegenericrenderer-color4ub.html
      """
      #  QQuickShapeGenericRenderer::Color4ub::Color4ub()
      self._noteCreation(
          QQuickShapeGenericRenderer.Color4ub, lambda: Rituals.callFrom(
              'QtQuickShapes',
              'ritual_ZN26QQuickShapeGenericRenderer8Color4ubC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickShapeGenericRenderer.Color4ub) -> None:
      """
      Notes what was given, for Qt's
      'QQuickShapeGenericRenderer::Color4ub::Color4ub(const
      QQuickShapeGenericRenderer::Color4ub &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshapegenericrenderer-color4ub.html

      Parameters
      ----------

      other : QQuickShapeGenericRenderer.Color4ub
        Passed on as a value: Qt reads the C++
        QQuickShapeGenericRenderer::Color4ub, which stays Python's own.
      """
      #  QQuickShapeGenericRenderer::Color4ub::Color4ub(const
      #      QQuickShapeGenericRenderer::Color4ub &other)
      self._noteCreation(
          QQuickShapeGenericRenderer.Color4ub, lambda: Rituals.callFrom(
              'QtQuickShapes',
              'ritual_ZN26QQuickShapeGenericRenderer8Color4ubC1ERKS0_',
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

  class ShapePathData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickShapeGenericRenderer::ShapePathData: a plain
    Python object standing in front of one C++
    QQuickShapeGenericRenderer::ShapePathData.

    C++ hands a QQuickShapeGenericRenderer::ShapePathData around as a copy,
    so every C++ QQuickShapeGenericRenderer::ShapePathData behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickShapeGenericRenderer::ShapePathData yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickShapeGenericRenderer::ShapePathData that Python can read are
    attributes, 17 in all: 'strokeWidth', 'triangulationScale', 'pen',
    'fillRule', 'path', 'fillGradient', 'strokeGradient',
    'fillTextureProviderItem', 'fillTransform', 'fillVertices',
    'fillIndices', 'indexType', 'strokeVertices', 'syncDirty',
    'effectiveDirty', 'pendingFill', 'pendingStroke'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickShapeGenericRenderer::ShapePathData::~ShapePathData()': the
      destructor: Python removes its C++
      QQuickShapeGenericRenderer::ShapePathData by it, and has no other use
      for it.
    - Qt's 'reads the data member Color4ub
      QQuickShapeGenericRenderer::ShapePathData::strokeColor': names
      'QQuickShapeGenericRenderer::Color4ub', which stands beside this class
      inside 'QQuickShapeGenericRenderer' and cannot be named from here.
    - Qt's 'reads the data member Color4ub
      QQuickShapeGenericRenderer::ShapePathData::fillColor': names
      'QQuickShapeGenericRenderer::Color4ub', which stands beside this class
      inside 'QQuickShapeGenericRenderer' and cannot be named from here.

    What to expect
    --------------

    - The C++ QQuickShapeGenericRenderer::ShapePathData is created at the
      first use, not by 'QQuickShapeGenericRenderer::ShapePathData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickShapeGenericRenderer::ShapePathData back
      gives a copy the ritual made for Python, in a new cute
      QQuickShapeGenericRenderer::ShapePathData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickShapeGenericRenderer::ShapePathData'

    #  Qt's '~QQuickShapeGenericRenderer::ShapePathData()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQuickShapeGenericRenderer::ShapePathData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN26QQuickShapeGenericRenderer13ShapePathDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickShapeGenericRenderer::ShapePathData,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    strokeWidth = Field()
    triangulationScale = Field()
    pen = Field()
    fillRule = Field()
    path = Field()
    fillGradient = Field()
    strokeGradient = Field()
    fillTextureProviderItem = Field()
    fillTransform = Field()
    fillVertices = Field()
    fillIndices = Field()
    indexType = Field()
    strokeVertices = Field()
    syncDirty = Field()
    effectiveDirty = Field()
    pendingFill = Field()
    pendingStroke = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @strokeWidth.GET
    def _getStrokeWidth(self) -> float:
      """
      Reads Qt's data member 'float
      QQuickShapeGenericRenderer::ShapePathData::strokeWidth'.
      """
      #  reads the data member float
      #      QQuickShapeGenericRenderer::ShapePathData::strokeWidth
      return self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData11strokeWi'
          'dth',
      )

    @triangulationScale.GET
    def _getTriangulationScale(self) -> float:
      """
      Reads Qt's data member 'float
      QQuickShapeGenericRenderer::ShapePathData::triangulationScale'.
      """
      #  reads the data member float
      #      QQuickShapeGenericRenderer::ShapePathData::triangulationScale
      return self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData18triangul'
          'ationScale',
      )

    @pen.GET
    def _getPen(self) -> QPen:
      """
      Reads Qt's data member 'QPen
      QQuickShapeGenericRenderer::ShapePathData::pen' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickShapeGenericRenderer::ShapePathData. It keeps this object alive
      while it is held.
      """
      #  reads the data member QPen
      #      QQuickShapeGenericRenderer::ShapePathData::pen
      address = self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData3pen',
      )
      from ..QtGui import QPen
      return QPen._cuteInside(address, self)

    @fillRule.GET
    def _getFillRule(self) -> Qt.FillRule:
      """
      Reads Qt's data member 'Qt::FillRule
      QQuickShapeGenericRenderer::ShapePathData::fillRule'.
      """
      #  reads the data member Qt::FillRule
      #      QQuickShapeGenericRenderer::ShapePathData::fillRule
      return Qt.FillRule(self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData8fillRule',
      ))

    @path.GET
    def _getPath(self) -> QPainterPath:
      """
      Reads Qt's data member 'QPainterPath
      QQuickShapeGenericRenderer::ShapePathData::path' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuickShapeGenericRenderer::ShapePathData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPainterPath
      #      QQuickShapeGenericRenderer::ShapePathData::path
      address = self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData4path',
      )
      from ..QtGui import QPainterPath
      return QPainterPath._cuteInside(address, self)

    @fillGradient.GET
    def _getFillGradient(self) -> QSGGradientCache.GradientDesc:
      """
      Reads Qt's data member 'QSGGradientCache::GradientDesc
      QQuickShapeGenericRenderer::ShapePathData::fillGradient' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QQuickShapeGenericRenderer::ShapePathData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QSGGradientCache::GradientDesc
      #      QQuickShapeGenericRenderer::ShapePathData::fillGradient
      address = self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData12fillGrad'
          'ient',
      )
      return QSGGradientCache.GradientDesc._cuteInside(address, self)

    @strokeGradient.GET
    def _getStrokeGradient(self) -> QSGGradientCache.GradientDesc:
      """
      Reads Qt's data member 'QSGGradientCache::GradientDesc
      QQuickShapeGenericRenderer::ShapePathData::strokeGradient' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQuickShapeGenericRenderer::ShapePathData. It keeps
      this object alive while it is held.
      """
      #  reads the data member QSGGradientCache::GradientDesc
      #      QQuickShapeGenericRenderer::ShapePathData::strokeGradient
      address = self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData14strokeGr'
          'adient',
      )
      return QSGGradientCache.GradientDesc._cuteInside(address, self)

    @fillTextureProviderItem.GET
    def _getFillTextureProviderItem(self) -> Optional[QQuickItem]:
      """
      Reads Qt's data member 'QQuickItem *
      QQuickShapeGenericRenderer::ShapePathData::fillTextureProviderItem'.
      """
      #  reads the data member QQuickItem *
      #      QQuickShapeGenericRenderer::ShapePathData::
      #      fillTextureProviderItem
      address = self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData23fillText'
          'ureProviderItem',
      )
      from ..QtQuick import QQuickItem
      return QQuickItem._cuteAt(address)

    @fillTransform.GET
    def _getFillTransform(self) -> QSGTransform:
      """
      Reads Qt's data member 'QSGTransform
      QQuickShapeGenericRenderer::ShapePathData::fillTransform' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQuickShapeGenericRenderer::ShapePathData. It keeps
      this object alive while it is held.
      """
      #  reads the data member QSGTransform
      #      QQuickShapeGenericRenderer::ShapePathData::fillTransform
      address = self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData13fillTran'
          'sform',
      )
      from ..QtQuick import QSGTransform
      return QSGTransform._cuteInside(address, self)

    @fillVertices.GET
    def _getFillVertices(self) -> QList[QSGGeometry.ColoredPoint2D]:
      """
      Reads Qt's data member 'QQuickShapeGenericRenderer::VertexContainerType
      QQuickShapeGenericRenderer::ShapePathData::fillVertices' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QQuickShapeGenericRenderer::ShapePathData. It keeps this
      object alive while it is held.
      """
      #  reads the data member VertexContainerType
      #      QQuickShapeGenericRenderer::ShapePathData::fillVertices
      address = self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData12fillVert'
          'ices',
      )
      return QList[QSGGeometry.ColoredPoint2D]._cuteInside(address, self)

    @fillIndices.GET
    def _getFillIndices(self) -> QList['quint32']:
      """
      Reads Qt's data member 'QQuickShapeGenericRenderer::IndexContainerType
      QQuickShapeGenericRenderer::ShapePathData::fillIndices' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QQuickShapeGenericRenderer::ShapePathData. It keeps this
      object alive while it is held.
      """
      #  reads the data member IndexContainerType
      #      QQuickShapeGenericRenderer::ShapePathData::fillIndices
      address = self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData11fillIndi'
          'ces',
      )
      return QList['quint32']._cuteInside(address, self)

    @indexType.GET
    def _getIndexType(self) -> QSGGeometry.Type:
      """
      Reads Qt's data member 'QSGGeometry::Type
      QQuickShapeGenericRenderer::ShapePathData::indexType'.
      """
      #  reads the data member QSGGeometry::Type
      #      QQuickShapeGenericRenderer::ShapePathData::indexType
      return QSGGeometry.Type(self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData9indexType',
      ))

    @strokeVertices.GET
    def _getStrokeVertices(self) -> QList[QSGGeometry.ColoredPoint2D]:
      """
      Reads Qt's data member 'QQuickShapeGenericRenderer::VertexContainerType
      QQuickShapeGenericRenderer::ShapePathData::strokeVertices' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQuickShapeGenericRenderer::ShapePathData. It keeps
      this object alive while it is held.
      """
      #  reads the data member VertexContainerType
      #      QQuickShapeGenericRenderer::ShapePathData::strokeVertices
      address = self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData14strokeVe'
          'rtices',
      )
      return QList[QSGGeometry.ColoredPoint2D]._cuteInside(address, self)

    @syncDirty.GET
    def _getSyncDirty(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickShapeGenericRenderer::ShapePathData::syncDirty'.
      """
      #  reads the data member int
      #      QQuickShapeGenericRenderer::ShapePathData::syncDirty
      return self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData9syncDirty',
      )

    @effectiveDirty.GET
    def _getEffectiveDirty(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickShapeGenericRenderer::ShapePathData::effectiveDirty'.
      """
      #  reads the data member int
      #      QQuickShapeGenericRenderer::ShapePathData::effectiveDirty
      return self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData14effectiv'
          'eDirty',
      )

    @pendingFill.GET
    def _getPendingFill(self) -> Optional[QQuickShapeFillRunnable]:
      """
      Reads Qt's data member 'QQuickShapeFillRunnable *
      QQuickShapeGenericRenderer::ShapePathData::pendingFill'.
      """
      #  reads the data member QQuickShapeFillRunnable *
      #      QQuickShapeGenericRenderer::ShapePathData::pendingFill
      address = self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData11pendingF'
          'ill',
      )
      from . import QQuickShapeFillRunnable
      return QQuickShapeFillRunnable._cuteAt(address)

    @pendingStroke.GET
    def _getPendingStroke(self) -> Optional[QQuickShapeStrokeRunnable]:
      """
      Reads Qt's data member 'QQuickShapeStrokeRunnable *
      QQuickShapeGenericRenderer::ShapePathData::pendingStroke'.
      """
      #  reads the data member QQuickShapeStrokeRunnable *
      #      QQuickShapeGenericRenderer::ShapePathData::pendingStroke
      address = self.uglySide.call(
          'ritual_get_26QQuickShapeGenericRenderer13ShapePathData13pendingS'
          'troke',
      )
      from . import QQuickShapeStrokeRunnable
      return QQuickShapeStrokeRunnable._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @strokeWidth.SET
    def _setStrokeWidth(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuickShapeGenericRenderer::ShapePathData::strokeWidth'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('strokeWidth', value, int, float)
      #  writes the data member float
      #      QQuickShapeGenericRenderer::ShapePathData::strokeWidth
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData11strokeWi'
          'dth',
          value,
      )

    @triangulationScale.SET
    def _setTriangulationScale(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuickShapeGenericRenderer::ShapePathData::triangulationScale'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('triangulationScale', value, int, float)
      #  writes the data member float
      #      QQuickShapeGenericRenderer::ShapePathData::triangulationScale
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData18triangul'
          'ationScale',
          value,
      )

    @pen.SET
    def _setPen(self, value: QPen) -> None:
      """
      Writes Qt's data member 'QPen
      QQuickShapeGenericRenderer::ShapePathData::pen'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QPen
      if not isinstance(value, QPen):
        raise TypeException('pen', value, QPen)
      #  writes the data member QPen
      #      QQuickShapeGenericRenderer::ShapePathData::pen
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData3pen',
          self._valueOf(value),
      )

    @fillRule.SET
    def _setFillRule(self, value: Qt.FillRule) -> None:
      """
      Writes Qt's data member 'Qt::FillRule
      QQuickShapeGenericRenderer::ShapePathData::fillRule'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.FillRule):
        raise TypeException('fillRule', value, Qt.FillRule)
      #  writes the data member Qt::FillRule
      #      QQuickShapeGenericRenderer::ShapePathData::fillRule
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData8fillRule',
          value.value,
      )

    @path.SET
    def _setPath(self, value: QPainterPath) -> None:
      """
      Writes Qt's data member 'QPainterPath
      QQuickShapeGenericRenderer::ShapePathData::path'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QPainterPath
      if not isinstance(value, QPainterPath):
        raise TypeException('path', value, QPainterPath)
      #  writes the data member QPainterPath
      #      QQuickShapeGenericRenderer::ShapePathData::path
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData4path',
          self._valueOf(value),
      )

    @fillGradient.SET
    def _setFillGradient(self, value: QSGGradientCache.GradientDesc) -> None:
      """
      Writes Qt's data member 'QSGGradientCache::GradientDesc
      QQuickShapeGenericRenderer::ShapePathData::fillGradient'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGGradientCache.GradientDesc):
        raise TypeException(
            'fillGradient', value, QSGGradientCache.GradientDesc)
      #  writes the data member QSGGradientCache::GradientDesc
      #      QQuickShapeGenericRenderer::ShapePathData::fillGradient
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData12fillGrad'
          'ient',
          self._valueOf(value),
      )

    @strokeGradient.SET
    def _setStrokeGradient(
        self,
        value: QSGGradientCache.GradientDesc,
    ) -> None:
      """
      Writes Qt's data member 'QSGGradientCache::GradientDesc
      QQuickShapeGenericRenderer::ShapePathData::strokeGradient'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGGradientCache.GradientDesc):
        raise TypeException(
            'strokeGradient', value, QSGGradientCache.GradientDesc)
      #  writes the data member QSGGradientCache::GradientDesc
      #      QQuickShapeGenericRenderer::ShapePathData::strokeGradient
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData14strokeGr'
          'adient',
          self._valueOf(value),
      )

    @fillTextureProviderItem.SET
    def _setFillTextureProviderItem(self, value: QQuickItem) -> None:
      """
      Writes Qt's data member 'QQuickItem *
      QQuickShapeGenericRenderer::ShapePathData::fillTextureProviderItem'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtQuick import QQuickItem
      if not isinstance(value, (QQuickItem, NoneType)):
        raise TypeException(
            'fillTextureProviderItem', value, QQuickItem, NoneType)
      #  writes the data member QQuickItem *
      #      QQuickShapeGenericRenderer::ShapePathData::
      #      fillTextureProviderItem
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData23fillText'
          'ureProviderItem',
          self._addressOf(value),
      )

    @fillTransform.SET
    def _setFillTransform(self, value: QSGTransform) -> None:
      """
      Writes Qt's data member 'QSGTransform
      QQuickShapeGenericRenderer::ShapePathData::fillTransform'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtQuick import QSGTransform
      if not isinstance(value, QSGTransform):
        raise TypeException('fillTransform', value, QSGTransform)
      #  writes the data member QSGTransform
      #      QQuickShapeGenericRenderer::ShapePathData::fillTransform
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData13fillTran'
          'sform',
          self._valueOf(value),
      )

    @fillVertices.SET
    def _setFillVertices(
        self,
        value: QList[QSGGeometry.ColoredPoint2D],
    ) -> None:
      """
      Writes Qt's data member
      'QQuickShapeGenericRenderer::VertexContainerType
      QQuickShapeGenericRenderer::ShapePathData::fillVertices'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QSGGeometry.ColoredPoint2D](value)
      if not isinstance(value, QList[QSGGeometry.ColoredPoint2D]):
        raise TypeException(
            'fillVertices', value, QList[QSGGeometry.ColoredPoint2D])
      #  writes the data member VertexContainerType
      #      QQuickShapeGenericRenderer::ShapePathData::fillVertices
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData12fillVert'
          'ices',
          self._valueOf(value),
      )

    @fillIndices.SET
    def _setFillIndices(self, value: QList['quint32']) -> None:
      """
      Writes Qt's data member 'QQuickShapeGenericRenderer::IndexContainerType
      QQuickShapeGenericRenderer::ShapePathData::fillIndices'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList['quint32'](value)
      if not isinstance(value, QList['quint32']):
        raise TypeException('fillIndices', value, QList['quint32'])
      #  writes the data member IndexContainerType
      #      QQuickShapeGenericRenderer::ShapePathData::fillIndices
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData11fillIndi'
          'ces',
          self._valueOf(value),
      )

    @indexType.SET
    def _setIndexType(self, value: QSGGeometry.Type) -> None:
      """
      Writes Qt's data member 'QSGGeometry::Type
      QQuickShapeGenericRenderer::ShapePathData::indexType'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGGeometry.Type):
        raise TypeException('indexType', value, QSGGeometry.Type)
      #  writes the data member QSGGeometry::Type
      #      QQuickShapeGenericRenderer::ShapePathData::indexType
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData9indexType',
          value.value,
      )

    @strokeVertices.SET
    def _setStrokeVertices(
        self,
        value: QList[QSGGeometry.ColoredPoint2D],
    ) -> None:
      """
      Writes Qt's data member
      'QQuickShapeGenericRenderer::VertexContainerType
      QQuickShapeGenericRenderer::ShapePathData::strokeVertices'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QSGGeometry.ColoredPoint2D](value)
      if not isinstance(value, QList[QSGGeometry.ColoredPoint2D]):
        raise TypeException(
            'strokeVertices', value, QList[QSGGeometry.ColoredPoint2D])
      #  writes the data member VertexContainerType
      #      QQuickShapeGenericRenderer::ShapePathData::strokeVertices
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData14strokeVe'
          'rtices',
          self._valueOf(value),
      )

    @syncDirty.SET
    def _setSyncDirty(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickShapeGenericRenderer::ShapePathData::syncDirty'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('syncDirty', value, int)
      #  writes the data member int
      #      QQuickShapeGenericRenderer::ShapePathData::syncDirty
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData9syncDirty',
          value,
      )

    @effectiveDirty.SET
    def _setEffectiveDirty(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickShapeGenericRenderer::ShapePathData::effectiveDirty'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('effectiveDirty', value, int)
      #  writes the data member int
      #      QQuickShapeGenericRenderer::ShapePathData::effectiveDirty
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData14effectiv'
          'eDirty',
          value,
      )

    @pendingFill.SET
    def _setPendingFill(self, value: QQuickShapeFillRunnable) -> None:
      """
      Writes Qt's data member 'QQuickShapeFillRunnable *
      QQuickShapeGenericRenderer::ShapePathData::pendingFill'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QQuickShapeFillRunnable
      if not isinstance(value, (QQuickShapeFillRunnable, NoneType)):
        raise TypeException(
            'pendingFill', value, QQuickShapeFillRunnable, NoneType)
      #  writes the data member QQuickShapeFillRunnable *
      #      QQuickShapeGenericRenderer::ShapePathData::pendingFill
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData11pendingF'
          'ill',
          self._addressOf(value),
      )

    @pendingStroke.SET
    def _setPendingStroke(self, value: QQuickShapeStrokeRunnable) -> None:
      """
      Writes Qt's data member 'QQuickShapeStrokeRunnable *
      QQuickShapeGenericRenderer::ShapePathData::pendingStroke'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QQuickShapeStrokeRunnable
      if not isinstance(value, (QQuickShapeStrokeRunnable, NoneType)):
        raise TypeException(
            'pendingStroke', value, QQuickShapeStrokeRunnable, NoneType)
      #  writes the data member QQuickShapeStrokeRunnable *
      #      QQuickShapeGenericRenderer::ShapePathData::pendingStroke
      self.uglySide.call(
          'ritual_set_26QQuickShapeGenericRenderer13ShapePathData13pendingS'
          'troke',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ShapePathData:
      """
      Gives a new QQuickShapeGenericRenderer::ShapePathData made by Qt's copy
      constructor: a C++ QQuickShapeGenericRenderer::ShapePathData of its
      own, which Python owns, holding what this one holds.
      """
      return QQuickShapeGenericRenderer.ShapePathData(self)

    def __deepcopy__(self, memo: dict) -> ShapePathData:
      """As '__copy__': C++ copies a QQuickShapeGenericRenderer::ShapePathData whole."""
      return QQuickShapeGenericRenderer.ShapePathData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickShapeGenericRenderer::ShapePathData::ShapePathData()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshapegenericrenderer-shapepathdata.html
      """
      #  QQuickShapeGenericRenderer::ShapePathData::ShapePathData()
      self._noteCreation(
          QQuickShapeGenericRenderer.ShapePathData, lambda: Rituals.callFrom(
              'QtQuickShapes',
              'ritual_ZN26QQuickShapeGenericRenderer13ShapePathDataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuickShapeGenericRenderer.ShapePathData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickShapeGenericRenderer::ShapePathData::ShapePathData(const
      QQuickShapeGenericRenderer::ShapePathData &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshapegenericrenderer-shapepathdata.html

      Parameters
      ----------

      other : QQuickShapeGenericRenderer.ShapePathData
        Passed on as a value: Qt reads the C++
        QQuickShapeGenericRenderer::ShapePathData, which stays Python's own.
      """
      #  QQuickShapeGenericRenderer::ShapePathData::ShapePathData(const
      #      QQuickShapeGenericRenderer::ShapePathData &other)
      self._noteCreation(
          QQuickShapeGenericRenderer.ShapePathData, lambda: Rituals.callFrom(
              'QtQuickShapes',
              'ritual_ZN26QQuickShapeGenericRenderer13ShapePathDataC1ERKS0_',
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

  #  Qt's 'QList<QQuickShapeGenericRenderer::ShapePathData>': the list of
  #  QQuickShapeGenericRenderer::ShapePathData, which 'QList[ShapePathData]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QQuickShapeGenericRenderer::ShapePathData.
  QList.createSpecialization(
      ShapePathData, 'value',
      make='ritual_list_make_QQuickShapeGenericRenderer__ShapePathData',
      add='ritual_list_add_QQuickShapeGenericRenderer__ShapePathData',
      size='ritual_list_size_QQuickShapeGenericRenderer__ShapePathData',
      at='ritual_list_at_QQuickShapeGenericRenderer__ShapePathData',
      drop='ritual_list_drop_QQuickShapeGenericRenderer__ShapePathData',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QPainterPath, Color4ub, int, int, int, bool, float)
  @overload(QPainterPath, Color4ub, int, int, NoneType, bool, float)
  @overload(QPainterPath, Color4ub, int, NoneType, int, bool, float)
  @overload(QPainterPath, Color4ub, int, NoneType, NoneType, bool, float)
  @overload(QPainterPath, Color4ub, NoneType, int, int, bool, float)
  @overload(QPainterPath, Color4ub, NoneType, int, NoneType, bool, float)
  @overload(QPainterPath, Color4ub, NoneType, NoneType, int, bool, float)
  @overload(
      QPainterPath, Color4ub, NoneType, NoneType, NoneType, bool, float,
  )
  def triangulateFill(
      path: QPainterPath,
      fillColor: Color4ub,
      fillVertices: Optional[int],
      fillIndices: Optional[int],
      indexType: Optional[int],
      supportsElementIndexUint: bool,
      triangulationScale: float,
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::triangulateFill(const
    QPainterPath &path, const Color4ub &fillColor, VertexContainerType
    *fillVertices, IndexContainerType *fillIndices, QSGGeometry::Type
    *indexType, bool supportsElementIndexUint, qreal triangulationScale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#triangulateFill

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    fillColor : Color4ub
      Passed on as a value: Qt reads the C++
      QQuickShapeGenericRenderer::Color4ub, which stays Python's own.

    fillVertices : Optional[int]
      The address of a 'QQuickShapeGenericRenderer::VertexContainerType',
      which no cute class stands for, as a number: an int, passed on as it
      is. None is passed on as no address.

    fillIndices : Optional[int]
      The address of a 'QQuickShapeGenericRenderer::IndexContainerType',
      which no cute class stands for, as a number: an int, passed on as it
      is. None is passed on as no address.

    indexType : Optional[int]
      The address of a 'QSGGeometry::Type', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

    supportsElementIndexUint : bool
      Passed on as it is.

    triangulationScale : float
      Passed on as it is.
    """
    #  void QQuickShapeGenericRenderer::triangulateFill(const QPainterPath
    #      &path, const Color4ub &fillColor, VertexContainerType
    #      *fillVertices, IndexContainerType *fillIndices, QSGGeometry::Type
    #      *indexType, bool supportsElementIndexUint, qreal
    #      triangulationScale)
    Rituals.callFrom(
        'QtQuickShapes',
        'ritual_ZN26QQuickShapeGenericRenderer15triangulateFillERK12QPainte'
        'rPathRKNS_8Color4ubEP5QListIN11QSGGeometry14ColoredPoint2DEEPS6_Ij'
        'EPNS7_4TypeEbd',
        CuteMixin._valueOf(path), CuteMixin._valueOf(fillColor),
        fillVertices, fillIndices, indexType, supportsElementIndexUint,
        triangulationScale,
    )

  @staticmethod
  @overload(QPainterPath, QPen, Color4ub, int, QSize, float)
  @overload(QPainterPath, QPen, Color4ub, NoneType, QSize, float)
  def triangulateStroke(
      path: QPainterPath,
      pen: QPen,
      strokeColor: Color4ub,
      strokeVertices: Optional[int],
      clipSize: QSize,
      triangulationScale: float,
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::triangulateStroke(const
    QPainterPath &path, const QPen &pen, const Color4ub &strokeColor,
    VertexContainerType *strokeVertices, const QSize &clipSize, qreal
    triangulationScale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#triangulateStroke

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    pen : QPen
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.

    strokeColor : Color4ub
      Passed on as a value: Qt reads the C++
      QQuickShapeGenericRenderer::Color4ub, which stays Python's own.

    strokeVertices : Optional[int]
      The address of a 'QQuickShapeGenericRenderer::VertexContainerType',
      which no cute class stands for, as a number: an int, passed on as it
      is. None is passed on as no address.

    clipSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    triangulationScale : float
      Passed on as it is.
    """
    #  void QQuickShapeGenericRenderer::triangulateStroke(const QPainterPath
    #      &path, const QPen &pen, const Color4ub &strokeColor,
    #      VertexContainerType *strokeVertices, const QSize &clipSize, qreal
    #      triangulationScale)
    Rituals.callFrom(
        'QtQuickShapes',
        'ritual_ZN26QQuickShapeGenericRenderer17triangulateStrokeERK12QPain'
        'terPathRK4QPenRKNS_8Color4ubEP5QListIN11QSGGeometry14ColoredPoint2'
        'DEERK5QSized',
        CuteMixin._valueOf(path), CuteMixin._valueOf(pen),
        CuteMixin._valueOf(strokeColor), strokeVertices,
        CuteMixin._valueOf(clipSize), triangulationScale,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapeGenericRenderer'

  #  A C++ QQuickShapeGenericRenderer Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickShapeGenericRenderer'

  #  Qt's '~QQuickShapeGenericRenderer()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickShapeGenericRenderer behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QQuickShapeGenericRendererD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickShapeGenericRenderer, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_item = Field()
  m_api = Field()
  m_rootNode = Field()
  m_sp = Field()
  m_accDirty = Field()
  m_asyncCallback = Field()
  m_asyncCallbackData = Field()
  m_rhiBackendInitialized = Field()
  m_supportsElementIndexUint = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.GET
  def _getM_item(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickShapeGenericRenderer::m_item'.
    """
    #  reads the data member QQuickItem * QQuickShapeGenericRenderer::m_item
    address = self.uglySide.call(
        'ritual_get_26QQuickShapeGenericRenderer6m_item',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_api.GET
  def _getM_api(self) -> QSGRendererInterface.GraphicsApi:
    """
    Reads Qt's data member 'QSGRendererInterface::GraphicsApi
    QQuickShapeGenericRenderer::m_api'.
    """
    #  reads the data member QSGRendererInterface::GraphicsApi
    #      QQuickShapeGenericRenderer::m_api
    return QSGRendererInterface.GraphicsApi(self.uglySide.call(
        'ritual_get_26QQuickShapeGenericRenderer5m_api',
    ))

  @m_rootNode.GET
  def _getM_rootNode(self) -> Optional[QQuickShapeGenericNode]:
    """
    Reads Qt's data member 'QQuickShapeGenericNode *
    QQuickShapeGenericRenderer::m_rootNode'.
    """
    #  reads the data member QQuickShapeGenericNode *
    #      QQuickShapeGenericRenderer::m_rootNode
    address = self.uglySide.call(
        'ritual_get_26QQuickShapeGenericRenderer10m_rootNode',
    )
    from . import QQuickShapeGenericNode
    return QQuickShapeGenericNode._cuteAt(address)

  @m_sp.GET
  def _getM_sp(self) -> QList[ShapePathData]:
    """
    Reads Qt's data member 'QList<QQuickShapeGenericRenderer::ShapePathData>
    QQuickShapeGenericRenderer::m_sp' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickShapeGenericRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ShapePathData>
    #      QQuickShapeGenericRenderer::m_sp
    address = self.uglySide.call(
        'ritual_get_26QQuickShapeGenericRenderer4m_sp',
    )
    return QList[QQuickShapeGenericRenderer.ShapePathData]._cuteInside(address, self)

  @m_accDirty.GET
  def _getM_accDirty(self) -> int:
    """
    Reads Qt's data member 'int QQuickShapeGenericRenderer::m_accDirty'.
    """
    #  reads the data member int QQuickShapeGenericRenderer::m_accDirty
    return self.uglySide.call(
        'ritual_get_26QQuickShapeGenericRenderer10m_accDirty',
    )

  @m_asyncCallback.GET
  def _getM_asyncCallback(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(void *)
    QQuickShapeGenericRenderer::m_asyncCallback'.
    """
    #  reads the data member void (*)(void *)
    #      QQuickShapeGenericRenderer::m_asyncCallback
    return self.uglySide.call(
        'ritual_get_26QQuickShapeGenericRenderer15m_asyncCallback',
    )

  @m_asyncCallbackData.GET
  def _getM_asyncCallbackData(self) -> Optional[int]:
    """
    Reads Qt's data member 'void *
    QQuickShapeGenericRenderer::m_asyncCallbackData'.
    """
    #  reads the data member void *
    #      QQuickShapeGenericRenderer::m_asyncCallbackData
    return self.uglySide.call(
        'ritual_get_26QQuickShapeGenericRenderer19m_asyncCallbackData',
    )

  @m_rhiBackendInitialized.GET
  def _getM_rhiBackendInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickShapeGenericRenderer::m_rhiBackendInitialized'.
    """
    #  reads the data member bool
    #      QQuickShapeGenericRenderer::m_rhiBackendInitialized
    return self.uglySide.call(
        'ritual_get_26QQuickShapeGenericRenderer23m_rhiBackendInitialized',
    )

  @m_supportsElementIndexUint.GET
  def _getM_supportsElementIndexUint(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickShapeGenericRenderer::m_supportsElementIndexUint'.
    """
    #  reads the data member bool
    #      QQuickShapeGenericRenderer::m_supportsElementIndexUint
    return self.uglySide.call(
        'ritual_get_26QQuickShapeGenericRenderer26m_supportsElementIndexUin'
        't',
    )

  def flags(self) -> QQuickAbstractPathRenderer.Flags:
    """
    Calls Qt's 'Flags QQuickShapeGenericRenderer::flags() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#flags

    Returns
    -------

    QQuickAbstractPathRenderer.Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QQuickShapeGenericRenderer::flags() const
    ritual = 'ritual_ZNK26QQuickShapeGenericRenderer5flagsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK26QQuickShapeGenericRenderer5flagsEv'
    return QQuickAbstractPathRenderer.Flags(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.SET
  def _setM_item(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickShapeGenericRenderer::m_item'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_item', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickShapeGenericRenderer::m_item
    self.uglySide.call(
        'ritual_set_26QQuickShapeGenericRenderer6m_item',
        self._addressOf(value),
    )

  @m_api.SET
  def _setM_api(self, value: QSGRendererInterface.GraphicsApi) -> None:
    """
    Writes Qt's data member 'QSGRendererInterface::GraphicsApi
    QQuickShapeGenericRenderer::m_api'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSGRendererInterface.GraphicsApi):
      raise TypeException('m_api', value, QSGRendererInterface.GraphicsApi)
    #  writes the data member QSGRendererInterface::GraphicsApi
    #      QQuickShapeGenericRenderer::m_api
    self.uglySide.call(
        'ritual_set_26QQuickShapeGenericRenderer5m_api', value.value,
    )

  @m_rootNode.SET
  def _setM_rootNode(self, value: QQuickShapeGenericNode) -> None:
    """
    Writes Qt's data member 'QQuickShapeGenericNode *
    QQuickShapeGenericRenderer::m_rootNode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickShapeGenericNode
    if not isinstance(value, (QQuickShapeGenericNode, NoneType)):
      raise TypeException(
          'm_rootNode', value, QQuickShapeGenericNode, NoneType)
    #  writes the data member QQuickShapeGenericNode *
    #      QQuickShapeGenericRenderer::m_rootNode
    self.uglySide.call(
        'ritual_set_26QQuickShapeGenericRenderer10m_rootNode',
        self._addressOf(value),
    )

  @m_sp.SET
  def _setM_sp(self, value: QList[ShapePathData]) -> None:
    """
    Writes Qt's data member 'QList<QQuickShapeGenericRenderer::ShapePathData>
    QQuickShapeGenericRenderer::m_sp'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickShapeGenericRenderer.ShapePathData](value)
    if not isinstance(value, QList[QQuickShapeGenericRenderer.ShapePathData]):
      raise TypeException(
          'm_sp', value, QList[QQuickShapeGenericRenderer.ShapePathData])
    #  writes the data member QList<ShapePathData>
    #      QQuickShapeGenericRenderer::m_sp
    self.uglySide.call(
        'ritual_set_26QQuickShapeGenericRenderer4m_sp', self._valueOf(value),
    )

  @m_accDirty.SET
  def _setM_accDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickShapeGenericRenderer::m_accDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_accDirty', value, int)
    #  writes the data member int QQuickShapeGenericRenderer::m_accDirty
    self.uglySide.call(
        'ritual_set_26QQuickShapeGenericRenderer10m_accDirty', value,
    )

  @m_rhiBackendInitialized.SET
  def _setM_rhiBackendInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickShapeGenericRenderer::m_rhiBackendInitialized'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_rhiBackendInitialized', value, bool)
    #  writes the data member bool
    #      QQuickShapeGenericRenderer::m_rhiBackendInitialized
    self.uglySide.call(
        'ritual_set_26QQuickShapeGenericRenderer23m_rhiBackendInitialized',
        value,
    )

  @m_supportsElementIndexUint.SET
  def _setM_supportsElementIndexUint(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickShapeGenericRenderer::m_supportsElementIndexUint'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_supportsElementIndexUint', value, bool)
    #  writes the data member bool
    #      QQuickShapeGenericRenderer::m_supportsElementIndexUint
    self.uglySide.call(
        'ritual_set_26QQuickShapeGenericRenderer26m_supportsElementIndexUin'
        't',
        value,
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
    Calls Qt's 'void QQuickShapeGenericRenderer::setPath(int index, const
    QPainterPath &path, QQuickShapePath::PathHints pathHints)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#setPath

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
    #  void QQuickShapeGenericRenderer::setPath(int index, const QPainterPath
    #      &path, QQuickShapePath::PathHints pathHints)
    ritual = (
        'ritual_ZN26QQuickShapeGenericRenderer7setPathEiRK12QPainterPath6QF'
        'lagsIN15QQuickShapePath8PathHintEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer7setPathEiRK12QPainterP'
          'ath6QFlagsIN15QQuickShapePath8PathHintEE')
    self.uglySide.call(ritual, index, self._valueOf(path), pathHints.value)

  @overload(int, QColor)
  def setStrokeColor(self, index: int, color: QColor) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::setStrokeColor(int index,
    const QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#setStrokeColor

    Parameters
    ----------

    index : int
      Passed on as it is.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickShapeGenericRenderer::setStrokeColor(int index, const
    #      QColor &color)
    ritual = (
        'ritual_ZN26QQuickShapeGenericRenderer14setStrokeColorEiRK6QColor')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer14setStrokeColorEiRK6QC'
          'olor')
    self.uglySide.call(ritual, index, self._valueOf(color))

  @overload(int, float)
  def setStrokeWidth(self, index: int, w: float) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::setStrokeWidth(int index,
    qreal w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#setStrokeWidth

    Parameters
    ----------

    index : int
      Passed on as it is.

    w : float
      Passed on as it is.
    """
    #  void QQuickShapeGenericRenderer::setStrokeWidth(int index, qreal w)
    ritual = 'ritual_ZN26QQuickShapeGenericRenderer14setStrokeWidthEid'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN26QQuickShapeGenericRenderer14setStrokeWidthEid'
    self.uglySide.call(ritual, index, w)

  @overload(int, bool)
  def setCosmeticStroke(self, index: int, c: bool) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::setCosmeticStroke(int index,
    bool c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#setCosmeticStroke

    Parameters
    ----------

    index : int
      Passed on as it is.

    c : bool
      Passed on as it is.
    """
    #  void QQuickShapeGenericRenderer::setCosmeticStroke(int index, bool c)
    ritual = 'ritual_ZN26QQuickShapeGenericRenderer17setCosmeticStrokeEib'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer17setCosmeticStrokeEib')
    self.uglySide.call(ritual, index, c)

  @overload(int, QColor)
  def setFillColor(self, index: int, color: QColor) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::setFillColor(int index,
    const QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#setFillColor

    Parameters
    ----------

    index : int
      Passed on as it is.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickShapeGenericRenderer::setFillColor(int index, const QColor
    #      &color)
    ritual = 'ritual_ZN26QQuickShapeGenericRenderer12setFillColorEiRK6QColor'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer12setFillColorEiRK6QCol'
          'or')
    self.uglySide.call(ritual, index, self._valueOf(color))

  @overload(int, QQuickShapePath.FillRule)
  def setFillRule(
      self,
      index: int,
      fillRule: QQuickShapePath.FillRule,
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::setFillRule(int index,
    QQuickShapePath::FillRule fillRule)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#setFillRule

    Parameters
    ----------

    index : int
      Passed on as it is.

    fillRule : QQuickShapePath.FillRule
      Passed on as its number.
    """
    #  void QQuickShapeGenericRenderer::setFillRule(int index,
    #      QQuickShapePath::FillRule fillRule)
    ritual = (
        'ritual_ZN26QQuickShapeGenericRenderer11setFillRuleEiN15QQuickShape'
        'Path8FillRuleE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer11setFillRuleEiN15QQuic'
          'kShapePath8FillRuleE')
    self.uglySide.call(ritual, index, fillRule.value)

  @overload(int, QQuickShapePath.JoinStyle, int)
  def setJoinStyle(
      self,
      index: int,
      joinStyle: QQuickShapePath.JoinStyle,
      miterLimit: int,
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::setJoinStyle(int index,
    QQuickShapePath::JoinStyle joinStyle, int miterLimit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#setJoinStyle

    Parameters
    ----------

    index : int
      Passed on as it is.

    joinStyle : QQuickShapePath.JoinStyle
      Passed on as its number.

    miterLimit : int
      Passed on as it is.
    """
    #  void QQuickShapeGenericRenderer::setJoinStyle(int index,
    #      QQuickShapePath::JoinStyle joinStyle, int miterLimit)
    ritual = (
        'ritual_ZN26QQuickShapeGenericRenderer12setJoinStyleEiN15QQuickShap'
        'ePath9JoinStyleEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer12setJoinStyleEiN15QQui'
          'ckShapePath9JoinStyleEi')
    self.uglySide.call(ritual, index, joinStyle.value, miterLimit)

  @overload(int, QQuickShapePath.CapStyle)
  def setCapStyle(
      self,
      index: int,
      capStyle: QQuickShapePath.CapStyle,
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::setCapStyle(int index,
    QQuickShapePath::CapStyle capStyle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#setCapStyle

    Parameters
    ----------

    index : int
      Passed on as it is.

    capStyle : QQuickShapePath.CapStyle
      Passed on as its number.
    """
    #  void QQuickShapeGenericRenderer::setCapStyle(int index,
    #      QQuickShapePath::CapStyle capStyle)
    ritual = (
        'ritual_ZN26QQuickShapeGenericRenderer11setCapStyleEiN15QQuickShape'
        'Path8CapStyleE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer11setCapStyleEiN15QQuic'
          'kShapePath8CapStyleE')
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
    Calls Qt's 'void QQuickShapeGenericRenderer::setStrokeStyle(int index,
    QQuickShapePath::StrokeStyle strokeStyle, qreal dashOffset, const
    QList<qreal> &dashPattern)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#setStrokeStyle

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
    #  void QQuickShapeGenericRenderer::setStrokeStyle(int index,
    #      QQuickShapePath::StrokeStyle strokeStyle, qreal dashOffset, const
    #      QList<qreal> &dashPattern)
    ritual = (
        'ritual_ZN26QQuickShapeGenericRenderer14setStrokeStyleEiN15QQuickSh'
        'apePath11StrokeStyleEdRK5QListIdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer14setStrokeStyleEiN15QQ'
          'uickShapePath11StrokeStyleEdRK5QListIdE')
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
    Calls Qt's 'void QQuickShapeGenericRenderer::setFillGradient(int index,
    QQuickShapeGradient *gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#setFillGradient

    Parameters
    ----------

    index : int
      Passed on as it is.

    gradient : Optional[QQuickShapeGradient]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeGenericRenderer::setFillGradient(int index,
    #      QQuickShapeGradient *gradient)
    ritual = (
        'ritual_ZN26QQuickShapeGenericRenderer15setFillGradientEiP19QQuickS'
        'hapeGradient')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer15setFillGradientEiP19Q'
          'QuickShapeGradient')
    self.uglySide.call(ritual, index, self._addressOf(gradient))

  @overload(int, QQuickShapeGradient)
  @overload(int, NoneType)
  def setStrokeGradient(
      self,
      index: int,
      gradient: Optional[QQuickShapeGradient],
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::setStrokeGradient(int index,
    QQuickShapeGradient *gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#setStrokeGradient

    Parameters
    ----------

    index : int
      Passed on as it is.

    gradient : Optional[QQuickShapeGradient]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeGenericRenderer::setStrokeGradient(int index,
    #      QQuickShapeGradient *gradient)
    ritual = (
        'ritual_ZN26QQuickShapeGenericRenderer17setStrokeGradientEiP19QQuic'
        'kShapeGradient')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer17setStrokeGradientEiP1'
          '9QQuickShapeGradient')
    self.uglySide.call(ritual, index, self._addressOf(gradient))

  @overload(int, QQuickItem)
  @overload(int, NoneType)
  def setFillTextureProvider(
      self,
      index: int,
      textureProviderItem: Optional[QQuickItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::setFillTextureProvider(int
    index, QQuickItem *textureProviderItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    textureProviderItem : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeGenericRenderer::setFillTextureProvider(int index,
    #      QQuickItem *textureProviderItem)
    ritual = (
        'ritual_ZN26QQuickShapeGenericRenderer22setFillTextureProviderEiP10'
        'QQuickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer22setFillTextureProvide'
          'rEiP10QQuickItem')
    self.uglySide.call(ritual, index, self._addressOf(textureProviderItem))

  @overload(int, QSGTransform)
  def setFillTransform(self, index: int, transform: QSGTransform) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::setFillTransform(int index,
    const QSGTransform &transform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#setFillTransform

    Parameters
    ----------

    index : int
      Passed on as it is.

    transform : QSGTransform
      Passed on as a value: Qt reads the C++ QSGTransform, which stays
      Python's own.
    """
    #  void QQuickShapeGenericRenderer::setFillTransform(int index, const
    #      QSGTransform &transform)
    ritual = (
        'ritual_ZN26QQuickShapeGenericRenderer16setFillTransformEiRK12QSGTr'
        'ansform')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer16setFillTransformEiRK1'
          '2QSGTransform')
    self.uglySide.call(ritual, index, self._valueOf(transform))

  @overload(int, float)
  def setTriangulationScale(self, index: int, scale: float) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::setTriangulationScale(int
    index, qreal scale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    scale : float
      Passed on as it is.
    """
    #  void QQuickShapeGenericRenderer::setTriangulationScale(int index,
    #      qreal scale)
    ritual = (
        'ritual_ZN26QQuickShapeGenericRenderer21setTriangulationScaleEid')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer21setTriangulationScale'
          'Eid')
    self.uglySide.call(ritual, index, scale)

  @overload(int, object)
  @overload(NoneType, object)
  def setAsyncCallback(self, a0: Optional[int], data: object) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::setAsyncCallback(void
    (*)(void *) a0, void *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#setAsyncCallback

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
    #  void QQuickShapeGenericRenderer::setAsyncCallback(void (*)(void *) a0,
    #      void *a1)
    data = self._memoryOf(data, None, True)
    ritual = (
        'ritual_ZN26QQuickShapeGenericRenderer16setAsyncCallbackEPFvPvES0_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer16setAsyncCallbackEPFvP'
          'vES0_')
    self.uglySide.call(ritual, a0, data[0])

  @overload(QQuickShapeGenericNode)
  @overload(NoneType)
  def setRootNode(self, node: Optional[QQuickShapeGenericNode]) -> None:
    """
    Calls Qt's 'void
    QQuickShapeGenericRenderer::setRootNode(QQuickShapeGenericNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#setRootNode

    Parameters
    ----------

    node : Optional[QQuickShapeGenericNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeGenericRenderer::setRootNode(QQuickShapeGenericNode
    #      *node)
    self.uglySide.call(
        'ritual_ZN26QQuickShapeGenericRenderer11setRootNodeEP22QQuickShapeG'
        'enericNode',
        self._addressOf(node),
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
    - Qt's 'QQuickShapeGenericRenderer::QQuickShapeGenericRenderer(QQuickItem
      *item)': leans on 'QQuickShapeGenericRenderer::endSync(bool)', which
      Qt's source does not mark for use from outside Qt and has no code for
      that could be taken.
    - Qt's 'QQuickShapeGenericRenderer::QQuickShapeGenericRenderer(const
      QQuickShapeGenericRenderer &other)': leans on
      'QQuickShapeGenericRenderer::endSync(bool)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickShapeGenericRenderer.__init__' has no cute function yet. "
        "Qt's "
        "'QQuickShapeGenericRenderer::QQuickShapeGenericRenderer(QQuickItem "
        "*item)': leans on 'QQuickShapeGenericRenderer::endSync(bool)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken. Qt's "
        "'QQuickShapeGenericRenderer::QQuickShapeGenericRenderer(const "
        "QQuickShapeGenericRenderer &other)': leans on "
        "'QQuickShapeGenericRenderer::endSync(bool)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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
    Calls Qt's 'void QQuickShapeGenericRenderer::beginSync(int totalCount,
    bool *countChanged)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#beginSync

    Parameters
    ----------

    totalCount : int
      Passed on as it is.

    Returns
    -------

    bool
      What Qt left in 'countChanged', in that order.
    """
    #  void QQuickShapeGenericRenderer::beginSync(int totalCount, bool
    #      *countChanged)
    countChanged = ctypes.c_bool()
    ritual = 'ritual_ZN26QQuickShapeGenericRenderer9beginSyncEiPb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN26QQuickShapeGenericRenderer9beginSyncEiPb'
    self.uglySide.call(ritual, totalCount, ctypes.addressof(countChanged))
    return countChanged.value

  @overload(bool)
  def endSync(self, async_: bool) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::endSync(bool async)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#endSync

    Parameters
    ----------

    async_ : bool
      Passed on as it is.
    """
    #  void QQuickShapeGenericRenderer::endSync(bool async)
    self.uglySide.call(
        'ritual_ZN26QQuickShapeGenericRenderer7endSyncEb', async_,
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def handleSceneChange(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void
    QQuickShapeGenericRenderer::handleSceneChange(QQuickWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#handleSceneChange

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeGenericRenderer::handleSceneChange(QQuickWindow
    #      *window)
    ritual = (
        'ritual_ZN26QQuickShapeGenericRenderer17handleSceneChangeEP12QQuick'
        'Window')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickShapeGenericRenderer17handleSceneChangeEP12'
          'QQuickWindow')
    self.uglySide.call(ritual, self._addressOf(window))

  def updateNode(self) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::updateNode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#updateNode
    """
    #  void QQuickShapeGenericRenderer::updateNode()
    self.uglySide.call('ritual_ZN26QQuickShapeGenericRenderer10updateNodeEv')

  def maybeUpdateAsyncItem(self) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::maybeUpdateAsyncItem()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html
    """
    #  void QQuickShapeGenericRenderer::maybeUpdateAsyncItem()
    self.uglySide.call(
        'ritual_ZN26QQuickShapeGenericRenderer20maybeUpdateAsyncItemEv',
    )

  @overload(ShapePathData, QQuickShapeGenericStrokeFillNode)
  @overload(ShapePathData, NoneType)
  @overload(NoneType, QQuickShapeGenericStrokeFillNode)
  @overload(NoneType, NoneType)
  def updateShadowDataInNode(
      self,
      d: Optional[ShapePathData],
      n: Optional[QQuickShapeGenericStrokeFillNode],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickShapeGenericRenderer::updateShadowDataInNode(ShapePathData *d,
    QQuickShapeGenericStrokeFillNode *n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html

    Parameters
    ----------

    d : Optional[ShapePathData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    n : Optional[QQuickShapeGenericStrokeFillNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeGenericRenderer::updateShadowDataInNode(ShapePathData
    #      *d, QQuickShapeGenericStrokeFillNode *n)
    self.uglySide.call(
        'ritual_ZN26QQuickShapeGenericRenderer22updateShadowDataInNodeEPNS_'
        '13ShapePathDataEP32QQuickShapeGenericStrokeFillNode',
        self._addressOf(d), self._addressOf(n),
    )

  @overload(ShapePathData, QQuickShapeGenericNode)
  @overload(ShapePathData, NoneType)
  @overload(NoneType, QQuickShapeGenericNode)
  @overload(NoneType, NoneType)
  def updateFillNode(
      self,
      d: Optional[ShapePathData],
      node: Optional[QQuickShapeGenericNode],
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeGenericRenderer::updateFillNode(ShapePathData
    *d, QQuickShapeGenericNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#updateFillNode

    Parameters
    ----------

    d : Optional[ShapePathData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QQuickShapeGenericNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeGenericRenderer::updateFillNode(ShapePathData *d,
    #      QQuickShapeGenericNode *node)
    self.uglySide.call(
        'ritual_ZN26QQuickShapeGenericRenderer14updateFillNodeEPNS_13ShapeP'
        'athDataEP22QQuickShapeGenericNode',
        self._addressOf(d), self._addressOf(node),
    )

  @overload(ShapePathData, QQuickShapeGenericNode)
  @overload(ShapePathData, NoneType)
  @overload(NoneType, QQuickShapeGenericNode)
  @overload(NoneType, NoneType)
  def updateStrokeNode(
      self,
      d: Optional[ShapePathData],
      node: Optional[QQuickShapeGenericNode],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickShapeGenericRenderer::updateStrokeNode(ShapePathData *d,
    QQuickShapeGenericNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericrenderer.html#updateStrokeNode

    Parameters
    ----------

    d : Optional[ShapePathData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QQuickShapeGenericNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeGenericRenderer::updateStrokeNode(ShapePathData *d,
    #      QQuickShapeGenericNode *node)
    self.uglySide.call(
        'ritual_ZN26QQuickShapeGenericRenderer16updateStrokeNodeEPNS_13Shap'
        'ePathDataEP22QQuickShapeGenericNode',
        self._addressOf(d), self._addressOf(node),
    )
