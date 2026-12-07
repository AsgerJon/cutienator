"""
QQuickShapeSoftwareRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapesoftwarerenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickShapeSoftwareRenderer to be private: it declares the class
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickShapeGradient, QQuickShapeSoftwareRenderNode
  from ..QtGui import QColor, QPainterPath
  from ..QtQuick import QQuickItem, QQuickWindow, QSGTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QPainterPath = WAIT['QPainterPath']
  QQuickItem = WAIT['QQuickItem']
  QQuickShapeGradient = WAIT['QQuickShapeGradient']
  QQuickShapeSoftwareRenderNode = WAIT['QQuickShapeSoftwareRenderNode']
  QQuickWindow = WAIT['QQuickWindow']
  QSGTransform = WAIT['QSGTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShapeSoftwareRenderer(QQuickAbstractPathRenderer):
  """
  The cute side of Qt's QQuickShapeSoftwareRenderer: a plain Python object
  standing in front of one C++ QQuickShapeSoftwareRenderer.

  It is built on the cute 'QQuickAbstractPathRenderer', as Qt's
  QQuickShapeSoftwareRenderer is built on Qt's QQuickAbstractPathRenderer,
  and has everything that class has.

  C++ hands a QQuickShapeSoftwareRenderer around as a copy, so every C++
  QQuickShapeSoftwareRenderer behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuickShapeSoftwareRenderer that has a ritual and
  that Python can call so far, 19 names in all: 'beginSync', 'setPath',
  'setStrokeColor', 'setStrokeWidth', 'setCosmeticStroke', 'setFillColor',
  'setFillRule', 'setJoinStyle', 'setCapStyle', 'setStrokeStyle',
  'setFillGradient', 'setStrokeGradient', 'setFillTextureProvider',
  'setFillTransform', 'setTriangulationScale', 'endSync',
  'handleSceneChange', 'updateNode', 'setNode'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's
  QQuickShapeSoftwareRenderer that Python can read are attributes, 3 in all:
  'm_node', 'm_accDirty', 'm_sp'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickShapeSoftwareRenderer::~QQuickShapeSoftwareRenderer()': the
    destructor: Python removes its C++ QQuickShapeSoftwareRenderer by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQuickShapeSoftwareRenderer is created at the first use, not by
    'QQuickShapeSoftwareRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickShapeSoftwareRenderer back gives a copy the
    ritual made for Python, in a new cute QQuickShapeSoftwareRenderer.
  """

  #  The enums Qt writes inside QQuickShapeSoftwareRenderer, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Dirty(CuteNum):
    """
    The enum 'QQuickShapeSoftwareRenderer::Dirty' of Qt, with the 5 names Qt
    gives in it.
    """

    DirtyPath = Kee[int](1)
    DirtyPen = Kee[int](2)
    DirtyFillRule = Kee[int](4)
    DirtyBrush = Kee[int](8)
    DirtyList = Kee[int](16)

  #  The classes Qt writes inside QQuickShapeSoftwareRenderer, each a class
  #  in here as in C++.

  class ShapePathGuiData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickShapeSoftwareRenderer::ShapePathGuiData: a
    plain Python object standing in front of one C++
    QQuickShapeSoftwareRenderer::ShapePathGuiData.

    C++ hands a QQuickShapeSoftwareRenderer::ShapePathGuiData around as a
    copy, so every C++ QQuickShapeSoftwareRenderer::ShapePathGuiData behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickShapeSoftwareRenderer::ShapePathGuiData yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQuickShapeSoftwareRenderer::ShapePathGuiData that Python can read
    are attributes, 8 in all: 'dirty', 'path', 'pen', 'strokeWidth',
    'triangulationScale', 'fillColor', 'brush', 'fillRule'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQuickShapeSoftwareRenderer::ShapePathGuiData::~ShapePathGuiData()':
      the destructor: Python removes its C++
      QQuickShapeSoftwareRenderer::ShapePathGuiData by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QQuickShapeSoftwareRenderer::ShapePathGuiData is created at the
      first use, not by 'QQuickShapeSoftwareRenderer::ShapePathGuiData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickShapeSoftwareRenderer::ShapePathGuiData back
      gives a copy the ritual made for Python, in a new cute
      QQuickShapeSoftwareRenderer::ShapePathGuiData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickShapeSoftwareRenderer::ShapePathGuiData'

    #  Qt's '~QQuickShapeSoftwareRenderer::ShapePathGuiData()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QQuickShapeSoftwareRenderer::ShapePathGuiData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN27QQuickShapeSoftwareRenderer16ShapePathGuiDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQuickShapeSoftwareRenderer::ShapePathGuiData, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    dirty = Field()
    path = Field()
    pen = Field()
    strokeWidth = Field()
    triangulationScale = Field()
    fillColor = Field()
    brush = Field()
    fillRule = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @dirty.GET
    def _getDirty(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickShapeSoftwareRenderer::ShapePathGuiData::dirty'.
      """
      #  reads the data member int
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::dirty
      return self.uglySide.call(
          'ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData5dirty',
      )

    @path.GET
    def _getPath(self) -> QPainterPath:
      """
      Reads Qt's data member 'QPainterPath
      QQuickShapeSoftwareRenderer::ShapePathGuiData::path' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuickShapeSoftwareRenderer::ShapePathGuiData. It keeps
      this object alive while it is held.
      """
      #  reads the data member QPainterPath
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::path
      address = self.uglySide.call(
          'ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData4path',
      )
      from ..QtGui import QPainterPath
      return QPainterPath._cuteInside(address, self)

    @pen.GET
    def _getPen(self) -> QPen:
      """
      Reads Qt's data member 'QPen
      QQuickShapeSoftwareRenderer::ShapePathGuiData::pen' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuickShapeSoftwareRenderer::ShapePathGuiData. It keeps
      this object alive while it is held.
      """
      #  reads the data member QPen
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::pen
      address = self.uglySide.call(
          'ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData3pen',
      )
      from ..QtGui import QPen
      return QPen._cuteInside(address, self)

    @strokeWidth.GET
    def _getStrokeWidth(self) -> float:
      """
      Reads Qt's data member 'float
      QQuickShapeSoftwareRenderer::ShapePathGuiData::strokeWidth'.
      """
      #  reads the data member float
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::strokeWidth
      return self.uglySide.call(
          'ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData11stro'
          'keWidth',
      )

    @triangulationScale.GET
    def _getTriangulationScale(self) -> float:
      """
      Reads Qt's data member 'float
      QQuickShapeSoftwareRenderer::ShapePathGuiData::triangulationScale'.
      """
      #  reads the data member float
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::
      #      triangulationScale
      return self.uglySide.call(
          'ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData18tria'
          'ngulationScale',
      )

    @fillColor.GET
    def _getFillColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor
      QQuickShapeSoftwareRenderer::ShapePathGuiData::fillColor' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQuickShapeSoftwareRenderer::ShapePathGuiData. It keeps
      this object alive while it is held.
      """
      #  reads the data member QColor
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::fillColor
      address = self.uglySide.call(
          'ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData9fillC'
          'olor',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @brush.GET
    def _getBrush(self) -> QBrush:
      """
      Reads Qt's data member 'QBrush
      QQuickShapeSoftwareRenderer::ShapePathGuiData::brush' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuickShapeSoftwareRenderer::ShapePathGuiData. It keeps
      this object alive while it is held.
      """
      #  reads the data member QBrush
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::brush
      address = self.uglySide.call(
          'ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData5brush',
      )
      from ..QtGui import QBrush
      return QBrush._cuteInside(address, self)

    @fillRule.GET
    def _getFillRule(self) -> Qt.FillRule:
      """
      Reads Qt's data member 'Qt::FillRule
      QQuickShapeSoftwareRenderer::ShapePathGuiData::fillRule'.
      """
      #  reads the data member Qt::FillRule
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::fillRule
      return Qt.FillRule(self.uglySide.call(
          'ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData8fillR'
          'ule',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @dirty.SET
    def _setDirty(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickShapeSoftwareRenderer::ShapePathGuiData::dirty'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('dirty', value, int)
      #  writes the data member int
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::dirty
      self.uglySide.call(
          'ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData5dirty',
          value,
      )

    @path.SET
    def _setPath(self, value: QPainterPath) -> None:
      """
      Writes Qt's data member 'QPainterPath
      QQuickShapeSoftwareRenderer::ShapePathGuiData::path'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QPainterPath
      if not isinstance(value, QPainterPath):
        raise TypeException('path', value, QPainterPath)
      #  writes the data member QPainterPath
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::path
      self.uglySide.call(
          'ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData4path',
          self._valueOf(value),
      )

    @pen.SET
    def _setPen(self, value: QPen) -> None:
      """
      Writes Qt's data member 'QPen
      QQuickShapeSoftwareRenderer::ShapePathGuiData::pen'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QPen
      if not isinstance(value, QPen):
        raise TypeException('pen', value, QPen)
      #  writes the data member QPen
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::pen
      self.uglySide.call(
          'ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData3pen',
          self._valueOf(value),
      )

    @strokeWidth.SET
    def _setStrokeWidth(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuickShapeSoftwareRenderer::ShapePathGuiData::strokeWidth'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('strokeWidth', value, int, float)
      #  writes the data member float
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::strokeWidth
      self.uglySide.call(
          'ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData11stro'
          'keWidth',
          value,
      )

    @triangulationScale.SET
    def _setTriangulationScale(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuickShapeSoftwareRenderer::ShapePathGuiData::triangulationScale'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('triangulationScale', value, int, float)
      #  writes the data member float
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::
      #      triangulationScale
      self.uglySide.call(
          'ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData18tria'
          'ngulationScale',
          value,
      )

    @fillColor.SET
    def _setFillColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      QQuickShapeSoftwareRenderer::ShapePathGuiData::fillColor'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('fillColor', value, QColor)
      #  writes the data member QColor
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::fillColor
      self.uglySide.call(
          'ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData9fillC'
          'olor',
          self._valueOf(value),
      )

    @brush.SET
    def _setBrush(self, value: QBrush) -> None:
      """
      Writes Qt's data member 'QBrush
      QQuickShapeSoftwareRenderer::ShapePathGuiData::brush'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QBrush
      if not isinstance(value, QBrush):
        raise TypeException('brush', value, QBrush)
      #  writes the data member QBrush
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::brush
      self.uglySide.call(
          'ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData5brush',
          self._valueOf(value),
      )

    @fillRule.SET
    def _setFillRule(self, value: Qt.FillRule) -> None:
      """
      Writes Qt's data member 'Qt::FillRule
      QQuickShapeSoftwareRenderer::ShapePathGuiData::fillRule'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.FillRule):
        raise TypeException('fillRule', value, Qt.FillRule)
      #  writes the data member Qt::FillRule
      #      QQuickShapeSoftwareRenderer::ShapePathGuiData::fillRule
      self.uglySide.call(
          'ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData8fillR'
          'ule',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ShapePathGuiData:
      """
      Gives a new QQuickShapeSoftwareRenderer::ShapePathGuiData made by Qt's
      copy constructor: a C++ QQuickShapeSoftwareRenderer::ShapePathGuiData
      of its own, which Python owns, holding what this one holds.
      """
      return QQuickShapeSoftwareRenderer.ShapePathGuiData(self)

    def __deepcopy__(self, memo: dict) -> ShapePathGuiData:
      """As '__copy__': C++ copies a QQuickShapeSoftwareRenderer::ShapePathGuiData whole."""
      return QQuickShapeSoftwareRenderer.ShapePathGuiData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickShapeSoftwareRenderer::ShapePathGuiData::ShapePathGuiData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshapesoftwarerenderer-shapepathguidata.html
      """
      #  QQuickShapeSoftwareRenderer::ShapePathGuiData::ShapePathGuiData()
      self._noteCreation(
          QQuickShapeSoftwareRenderer.ShapePathGuiData,
          lambda: Rituals.callFrom(
              'QtQuickShapes',
              'ritual_ZN27QQuickShapeSoftwareRenderer16ShapePathGuiDataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuickShapeSoftwareRenderer.ShapePathGuiData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickShapeSoftwareRenderer::ShapePathGuiData::ShapePathGuiData(const
      QQuickShapeSoftwareRenderer::ShapePathGuiData &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshapesoftwarerenderer-shapepathguidata.html

      Parameters
      ----------

      other : QQuickShapeSoftwareRenderer.ShapePathGuiData
        Passed on as a value: Qt reads the C++
        QQuickShapeSoftwareRenderer::ShapePathGuiData, which stays Python's
        own.
      """
      #  QQuickShapeSoftwareRenderer::ShapePathGuiData::ShapePathGuiData(
      #      const QQuickShapeSoftwareRenderer::ShapePathGuiData &other)
      self._noteCreation(
          QQuickShapeSoftwareRenderer.ShapePathGuiData,
          lambda: Rituals.callFrom(
              'QtQuickShapes',
              'ritual_ZN27QQuickShapeSoftwareRenderer16ShapePathGuiDataC1ER'
              'KS0_',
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

  #  Qt's 'QList<QQuickShapeSoftwareRenderer::ShapePathGuiData>': the list of
  #  QQuickShapeSoftwareRenderer::ShapePathGuiData, which
  #  'QList[ShapePathGuiData]' gives. It is made here, so that there is one
  #  as soon as there can be a QQuickShapeSoftwareRenderer::ShapePathGuiData.
  QList.createSpecialization(
      ShapePathGuiData, 'value',
      make='ritual_list_make_QQuickShapeSoftwareRenderer__ShapePathGuiData',
      add='ritual_list_add_QQuickShapeSoftwareRenderer__ShapePathGuiData',
      size='ritual_list_size_QQuickShapeSoftwareRenderer__ShapePathGuiData',
      at='ritual_list_at_QQuickShapeSoftwareRenderer__ShapePathGuiData',
      drop='ritual_list_drop_QQuickShapeSoftwareRenderer__ShapePathGuiData',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapeSoftwareRenderer'

  #  Qt's '~QQuickShapeSoftwareRenderer()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickShapeSoftwareRenderer behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QQuickShapeSoftwareRendererD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickShapeSoftwareRenderer, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_node = Field()
  m_accDirty = Field()
  m_sp = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_node.GET
  def _getM_node(self) -> Optional[QQuickShapeSoftwareRenderNode]:
    """
    Reads Qt's data member 'QQuickShapeSoftwareRenderNode *
    QQuickShapeSoftwareRenderer::m_node'.
    """
    #  reads the data member QQuickShapeSoftwareRenderNode *
    #      QQuickShapeSoftwareRenderer::m_node
    address = self.uglySide.call(
        'ritual_get_27QQuickShapeSoftwareRenderer6m_node',
    )
    from . import QQuickShapeSoftwareRenderNode
    return QQuickShapeSoftwareRenderNode._cuteAt(address)

  @m_accDirty.GET
  def _getM_accDirty(self) -> int:
    """
    Reads Qt's data member 'int QQuickShapeSoftwareRenderer::m_accDirty'.
    """
    #  reads the data member int QQuickShapeSoftwareRenderer::m_accDirty
    return self.uglySide.call(
        'ritual_get_27QQuickShapeSoftwareRenderer10m_accDirty',
    )

  @m_sp.GET
  def _getM_sp(self) -> QList[ShapePathGuiData]:
    """
    Reads Qt's data member
    'QList<QQuickShapeSoftwareRenderer::ShapePathGuiData>
    QQuickShapeSoftwareRenderer::m_sp' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickShapeSoftwareRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ShapePathGuiData>
    #      QQuickShapeSoftwareRenderer::m_sp
    address = self.uglySide.call(
        'ritual_get_27QQuickShapeSoftwareRenderer4m_sp',
    )
    return QList[QQuickShapeSoftwareRenderer.ShapePathGuiData]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_node.SET
  def _setM_node(self, value: QQuickShapeSoftwareRenderNode) -> None:
    """
    Writes Qt's data member 'QQuickShapeSoftwareRenderNode *
    QQuickShapeSoftwareRenderer::m_node'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickShapeSoftwareRenderNode
    if not isinstance(value, (QQuickShapeSoftwareRenderNode, NoneType)):
      raise TypeException(
          'm_node', value, QQuickShapeSoftwareRenderNode, NoneType)
    #  writes the data member QQuickShapeSoftwareRenderNode *
    #      QQuickShapeSoftwareRenderer::m_node
    self.uglySide.call(
        'ritual_set_27QQuickShapeSoftwareRenderer6m_node',
        self._addressOf(value),
    )

  @m_accDirty.SET
  def _setM_accDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickShapeSoftwareRenderer::m_accDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_accDirty', value, int)
    #  writes the data member int QQuickShapeSoftwareRenderer::m_accDirty
    self.uglySide.call(
        'ritual_set_27QQuickShapeSoftwareRenderer10m_accDirty', value,
    )

  @m_sp.SET
  def _setM_sp(self, value: QList[ShapePathGuiData]) -> None:
    """
    Writes Qt's data member
    'QList<QQuickShapeSoftwareRenderer::ShapePathGuiData>
    QQuickShapeSoftwareRenderer::m_sp'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickShapeSoftwareRenderer.ShapePathGuiData](value)
    if not isinstance(value, QList[QQuickShapeSoftwareRenderer.ShapePathGuiData]):
      raise TypeException(
          'm_sp', value, QList[QQuickShapeSoftwareRenderer.ShapePathGuiData])
    #  writes the data member QList<ShapePathGuiData>
    #      QQuickShapeSoftwareRenderer::m_sp
    self.uglySide.call(
        'ritual_set_27QQuickShapeSoftwareRenderer4m_sp',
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
    Calls Qt's 'void QQuickShapeSoftwareRenderer::setPath(int index, const
    QPainterPath &path, QQuickShapePath::PathHints pathHints)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#setPath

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
    #  void QQuickShapeSoftwareRenderer::setPath(int index, const
    #      QPainterPath &path, QQuickShapePath::PathHints pathHints)
    ritual = (
        'ritual_ZN27QQuickShapeSoftwareRenderer7setPathEiRK12QPainterPath6Q'
        'FlagsIN15QQuickShapePath8PathHintEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer7setPathEiRK12QPainter'
          'Path6QFlagsIN15QQuickShapePath8PathHintEE')
    self.uglySide.call(ritual, index, self._valueOf(path), pathHints.value)

  @overload(int, QColor)
  def setStrokeColor(self, index: int, color: QColor) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderer::setStrokeColor(int index,
    const QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#setStrokeColor

    Parameters
    ----------

    index : int
      Passed on as it is.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickShapeSoftwareRenderer::setStrokeColor(int index, const
    #      QColor &color)
    ritual = (
        'ritual_ZN27QQuickShapeSoftwareRenderer14setStrokeColorEiRK6QColor')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer14setStrokeColorEiRK6Q'
          'Color')
    self.uglySide.call(ritual, index, self._valueOf(color))

  @overload(int, float)
  def setStrokeWidth(self, index: int, w: float) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderer::setStrokeWidth(int index,
    qreal w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#setStrokeWidth

    Parameters
    ----------

    index : int
      Passed on as it is.

    w : float
      Passed on as it is.
    """
    #  void QQuickShapeSoftwareRenderer::setStrokeWidth(int index, qreal w)
    ritual = 'ritual_ZN27QQuickShapeSoftwareRenderer14setStrokeWidthEid'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer14setStrokeWidthEid')
    self.uglySide.call(ritual, index, w)

  @overload(int, bool)
  def setCosmeticStroke(self, index: int, c: bool) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderer::setCosmeticStroke(int
    index, bool c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#setCosmeticStroke

    Parameters
    ----------

    index : int
      Passed on as it is.

    c : bool
      Passed on as it is.
    """
    #  void QQuickShapeSoftwareRenderer::setCosmeticStroke(int index, bool c)
    ritual = 'ritual_ZN27QQuickShapeSoftwareRenderer17setCosmeticStrokeEib'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer17setCosmeticStrokeEib')
    self.uglySide.call(ritual, index, c)

  @overload(int, QColor)
  def setFillColor(self, index: int, color: QColor) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderer::setFillColor(int index,
    const QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#setFillColor

    Parameters
    ----------

    index : int
      Passed on as it is.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickShapeSoftwareRenderer::setFillColor(int index, const QColor
    #      &color)
    ritual = (
        'ritual_ZN27QQuickShapeSoftwareRenderer12setFillColorEiRK6QColor')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer12setFillColorEiRK6QCo'
          'lor')
    self.uglySide.call(ritual, index, self._valueOf(color))

  @overload(int, QQuickShapePath.FillRule)
  def setFillRule(
      self,
      index: int,
      fillRule: QQuickShapePath.FillRule,
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderer::setFillRule(int index,
    QQuickShapePath::FillRule fillRule)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#setFillRule

    Parameters
    ----------

    index : int
      Passed on as it is.

    fillRule : QQuickShapePath.FillRule
      Passed on as its number.
    """
    #  void QQuickShapeSoftwareRenderer::setFillRule(int index,
    #      QQuickShapePath::FillRule fillRule)
    ritual = (
        'ritual_ZN27QQuickShapeSoftwareRenderer11setFillRuleEiN15QQuickShap'
        'ePath8FillRuleE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer11setFillRuleEiN15QQui'
          'ckShapePath8FillRuleE')
    self.uglySide.call(ritual, index, fillRule.value)

  @overload(int, QQuickShapePath.JoinStyle, int)
  def setJoinStyle(
      self,
      index: int,
      joinStyle: QQuickShapePath.JoinStyle,
      miterLimit: int,
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderer::setJoinStyle(int index,
    QQuickShapePath::JoinStyle joinStyle, int miterLimit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#setJoinStyle

    Parameters
    ----------

    index : int
      Passed on as it is.

    joinStyle : QQuickShapePath.JoinStyle
      Passed on as its number.

    miterLimit : int
      Passed on as it is.
    """
    #  void QQuickShapeSoftwareRenderer::setJoinStyle(int index,
    #      QQuickShapePath::JoinStyle joinStyle, int miterLimit)
    ritual = (
        'ritual_ZN27QQuickShapeSoftwareRenderer12setJoinStyleEiN15QQuickSha'
        'pePath9JoinStyleEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer12setJoinStyleEiN15QQu'
          'ickShapePath9JoinStyleEi')
    self.uglySide.call(ritual, index, joinStyle.value, miterLimit)

  @overload(int, QQuickShapePath.CapStyle)
  def setCapStyle(
      self,
      index: int,
      capStyle: QQuickShapePath.CapStyle,
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderer::setCapStyle(int index,
    QQuickShapePath::CapStyle capStyle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#setCapStyle

    Parameters
    ----------

    index : int
      Passed on as it is.

    capStyle : QQuickShapePath.CapStyle
      Passed on as its number.
    """
    #  void QQuickShapeSoftwareRenderer::setCapStyle(int index,
    #      QQuickShapePath::CapStyle capStyle)
    ritual = (
        'ritual_ZN27QQuickShapeSoftwareRenderer11setCapStyleEiN15QQuickShap'
        'ePath8CapStyleE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer11setCapStyleEiN15QQui'
          'ckShapePath8CapStyleE')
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
    Calls Qt's 'void QQuickShapeSoftwareRenderer::setStrokeStyle(int index,
    QQuickShapePath::StrokeStyle strokeStyle, qreal dashOffset, const
    QList<qreal> &dashPattern)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#setStrokeStyle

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
    #  void QQuickShapeSoftwareRenderer::setStrokeStyle(int index,
    #      QQuickShapePath::StrokeStyle strokeStyle, qreal dashOffset, const
    #      QList<qreal> &dashPattern)
    ritual = (
        'ritual_ZN27QQuickShapeSoftwareRenderer14setStrokeStyleEiN15QQuickS'
        'hapePath11StrokeStyleEdRK5QListIdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer14setStrokeStyleEiN15Q'
          'QuickShapePath11StrokeStyleEdRK5QListIdE')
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
    Calls Qt's 'void QQuickShapeSoftwareRenderer::setFillGradient(int index,
    QQuickShapeGradient *gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#setFillGradient

    Parameters
    ----------

    index : int
      Passed on as it is.

    gradient : Optional[QQuickShapeGradient]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeSoftwareRenderer::setFillGradient(int index,
    #      QQuickShapeGradient *gradient)
    ritual = (
        'ritual_ZN27QQuickShapeSoftwareRenderer15setFillGradientEiP19QQuick'
        'ShapeGradient')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer15setFillGradientEiP19'
          'QQuickShapeGradient')
    self.uglySide.call(ritual, index, self._addressOf(gradient))

  @overload(int, QQuickShapeGradient)
  @overload(int, NoneType)
  def setStrokeGradient(
      self,
      index: int,
      gradient: Optional[QQuickShapeGradient],
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderer::setStrokeGradient(int
    index, QQuickShapeGradient *gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#setStrokeGradient

    Parameters
    ----------

    index : int
      Passed on as it is.

    gradient : Optional[QQuickShapeGradient]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeSoftwareRenderer::setStrokeGradient(int index,
    #      QQuickShapeGradient *gradient)
    ritual = (
        'ritual_ZN27QQuickShapeSoftwareRenderer17setStrokeGradientEiP19QQui'
        'ckShapeGradient')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer17setStrokeGradientEiP'
          '19QQuickShapeGradient')
    self.uglySide.call(ritual, index, self._addressOf(gradient))

  @overload(int, QQuickItem)
  @overload(int, NoneType)
  def setFillTextureProvider(
      self,
      index: int,
      textureProviderItem: Optional[QQuickItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderer::setFillTextureProvider(int
    index, QQuickItem *textureProviderItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    textureProviderItem : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeSoftwareRenderer::setFillTextureProvider(int index,
    #      QQuickItem *textureProviderItem)
    ritual = (
        'ritual_ZN27QQuickShapeSoftwareRenderer22setFillTextureProviderEiP1'
        '0QQuickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer22setFillTextureProvid'
          'erEiP10QQuickItem')
    self.uglySide.call(ritual, index, self._addressOf(textureProviderItem))

  @overload(int, QSGTransform)
  def setFillTransform(self, index: int, transform: QSGTransform) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderer::setFillTransform(int index,
    const QSGTransform &transform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#setFillTransform

    Parameters
    ----------

    index : int
      Passed on as it is.

    transform : QSGTransform
      Passed on as a value: Qt reads the C++ QSGTransform, which stays
      Python's own.
    """
    #  void QQuickShapeSoftwareRenderer::setFillTransform(int index, const
    #      QSGTransform &transform)
    ritual = (
        'ritual_ZN27QQuickShapeSoftwareRenderer16setFillTransformEiRK12QSGT'
        'ransform')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer16setFillTransformEiRK'
          '12QSGTransform')
    self.uglySide.call(ritual, index, self._valueOf(transform))

  @overload(int, float)
  def setTriangulationScale(self, index: int, scale: float) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderer::setTriangulationScale(int
    index, qreal scale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    scale : float
      Passed on as it is.
    """
    #  void QQuickShapeSoftwareRenderer::setTriangulationScale(int index,
    #      qreal scale)
    ritual = (
        'ritual_ZN27QQuickShapeSoftwareRenderer21setTriangulationScaleEid')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer21setTriangulationScal'
          'eEid')
    self.uglySide.call(ritual, index, scale)

  @overload(QQuickShapeSoftwareRenderNode)
  @overload(NoneType)
  def setNode(self, node: Optional[QQuickShapeSoftwareRenderNode]) -> None:
    """
    Calls Qt's 'void
    QQuickShapeSoftwareRenderer::setNode(QQuickShapeSoftwareRenderNode
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#setNode

    Parameters
    ----------

    node : Optional[QQuickShapeSoftwareRenderNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QQuickShapeSoftwareRenderer::setNode(QQuickShapeSoftwareRenderNode
    #      *node)
    self.uglySide.call(
        'ritual_ZN27QQuickShapeSoftwareRenderer7setNodeEP29QQuickShapeSoftw'
        'areRenderNode',
        self._addressOf(node),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickShapeSoftwareRenderer:
    """
    Gives a new QQuickShapeSoftwareRenderer made by Qt's copy constructor: a
    C++ QQuickShapeSoftwareRenderer of its own, which Python owns, holding
    what this one holds.
    """
    return QQuickShapeSoftwareRenderer(self)

  def __deepcopy__(self, memo: dict) -> QQuickShapeSoftwareRenderer:
    """As '__copy__': C++ copies a QQuickShapeSoftwareRenderer whole."""
    return QQuickShapeSoftwareRenderer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShapeSoftwareRenderer::QQuickShapeSoftwareRenderer()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html
    """
    #  QQuickShapeSoftwareRenderer::QQuickShapeSoftwareRenderer()
    self._noteCreation(QQuickShapeSoftwareRenderer, lambda: Rituals.callFrom(
        'QtQuickShapes', 'ritual_ZN27QQuickShapeSoftwareRendererC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickShapeSoftwareRenderer) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShapeSoftwareRenderer::QQuickShapeSoftwareRenderer(const
    QQuickShapeSoftwareRenderer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html

    Parameters
    ----------

    other : QQuickShapeSoftwareRenderer
      Passed on as a value: Qt reads the C++ QQuickShapeSoftwareRenderer,
      which stays Python's own.
    """
    #  QQuickShapeSoftwareRenderer::QQuickShapeSoftwareRenderer(const
    #      QQuickShapeSoftwareRenderer &other)
    self._noteCreation(QQuickShapeSoftwareRenderer, lambda: Rituals.callFrom(
        'QtQuickShapes', 'ritual_ZN27QQuickShapeSoftwareRendererC1ERKS_',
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
    Calls Qt's 'void QQuickShapeSoftwareRenderer::beginSync(int totalCount,
    bool *countChanged)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#beginSync

    Parameters
    ----------

    totalCount : int
      Passed on as it is.

    Returns
    -------

    bool
      What Qt left in 'countChanged', in that order.
    """
    #  void QQuickShapeSoftwareRenderer::beginSync(int totalCount, bool
    #      *countChanged)
    countChanged = ctypes.c_bool()
    ritual = 'ritual_ZN27QQuickShapeSoftwareRenderer9beginSyncEiPb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QQuickShapeSoftwareRenderer9beginSyncEiPb'
    self.uglySide.call(ritual, totalCount, ctypes.addressof(countChanged))
    return countChanged.value

  @overload(bool)
  def endSync(self, async_: bool) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderer::endSync(bool async)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#endSync

    Parameters
    ----------

    async_ : bool
      Passed on as it is.
    """
    #  void QQuickShapeSoftwareRenderer::endSync(bool async)
    ritual = 'ritual_ZN27QQuickShapeSoftwareRenderer7endSyncEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QQuickShapeSoftwareRenderer7endSyncEb'
    self.uglySide.call(ritual, async_)

  @overload(QQuickWindow)
  @overload(NoneType)
  def handleSceneChange(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void
    QQuickShapeSoftwareRenderer::handleSceneChange(QQuickWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#handleSceneChange

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeSoftwareRenderer::handleSceneChange(QQuickWindow
    #      *window)
    ritual = (
        'ritual_ZN27QQuickShapeSoftwareRenderer17handleSceneChangeEP12QQuic'
        'kWindow')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickShapeSoftwareRenderer17handleSceneChangeEP1'
          '2QQuickWindow')
    self.uglySide.call(ritual, self._addressOf(window))

  def updateNode(self) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderer::updateNode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerenderer.html#updateNode
    """
    #  void QQuickShapeSoftwareRenderer::updateNode()
    ritual = 'ritual_ZN27QQuickShapeSoftwareRenderer10updateNodeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QQuickShapeSoftwareRenderer10updateNodeEv'
    self.uglySide.call(ritual)
