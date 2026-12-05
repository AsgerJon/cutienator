"""
QQuickShapeSoftwareRenderNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapesoftwarerenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickShapeSoftwareRenderNode to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick import QSGRenderNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF
  from . import QQuickShape
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickShape = WAIT['QQuickShape']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShapeSoftwareRenderNode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickShapeSoftwareRenderNode: a plain Python object
  standing in front of one C++ QQuickShapeSoftwareRenderNode.

  What exists
  -----------

  Every function of Qt's QQuickShapeSoftwareRenderNode that has a ritual and
  that Python can call so far, 5 names in all: 'render', 'releaseResources',
  'changedStates', 'flags', 'rect'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickShapeSoftwareRenderNode that
  Python can read are attributes, 3 in all: 'm_item', 'm_sp',
  'm_boundingRect'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickShapeSoftwareRenderNode::~QQuickShapeSoftwareRenderNode()':
    the destructor: Python never removes a C++ QQuickShapeSoftwareRenderNode.

  What to expect
  --------------

  - The C++ QQuickShapeSoftwareRenderNode is created at the first use, not by
    'QQuickShapeSoftwareRenderNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickShapeSoftwareRenderNode.
  """

  #  The classes Qt writes inside QQuickShapeSoftwareRenderNode, each a class
  #  in here as in C++.

  class ShapePathRenderData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickShapeSoftwareRenderNode::ShapePathRenderData:
    a plain Python object standing in front of one C++
    QQuickShapeSoftwareRenderNode::ShapePathRenderData.

    C++ hands a QQuickShapeSoftwareRenderNode::ShapePathRenderData around as
    a copy, so every C++ QQuickShapeSoftwareRenderNode::ShapePathRenderData
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickShapeSoftwareRenderNode::ShapePathRenderData
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QQuickShapeSoftwareRenderNode::ShapePathRenderData that
    Python can read are attributes, 5 in all: 'path', 'pen', 'strokeWidth',
    'triangulationScale', 'brush'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickShapeSoftwareRenderNode::ShapePathRenderData::
      ~ShapePathRenderData()': the destructor: Python removes its C++
      QQuickShapeSoftwareRenderNode::ShapePathRenderData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQuickShapeSoftwareRenderNode::ShapePathRenderData is created
      at the first use, not by
      'QQuickShapeSoftwareRenderNode::ShapePathRenderData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickShapeSoftwareRenderNode::ShapePathRenderData
      back gives a copy the ritual made for Python, in a new cute
      QQuickShapeSoftwareRenderNode::ShapePathRenderData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickShapeSoftwareRenderNode::ShapePathRenderData'

    #  Qt's '~QQuickShapeSoftwareRenderNode::ShapePathRenderData()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QQuickShapeSoftwareRenderNode::ShapePathRenderData behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QQuickShapeSoftwareRenderNode19ShapePathRenderDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQuickShapeSoftwareRenderNode::ShapePathRenderData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    path = Field()
    pen = Field()
    strokeWidth = Field()
    triangulationScale = Field()
    brush = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @path.GET
    def _getPath(self) -> QPainterPath:
      """
      Reads Qt's data member 'QPainterPath
      QQuickShapeSoftwareRenderNode::ShapePathRenderData::path' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQuickShapeSoftwareRenderNode::ShapePathRenderData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QPainterPath
      #      QQuickShapeSoftwareRenderNode::ShapePathRenderData::path
      address = self.uglySide.call(
          'ritual_get_29QQuickShapeSoftwareRenderNode19ShapePathRenderData4'
          'path',
      )
      from ..QtGui import QPainterPath
      return QPainterPath._cuteInside(address, self)

    @pen.GET
    def _getPen(self) -> QPen:
      """
      Reads Qt's data member 'QPen
      QQuickShapeSoftwareRenderNode::ShapePathRenderData::pen' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QQuickShapeSoftwareRenderNode::ShapePathRenderData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QPen
      #      QQuickShapeSoftwareRenderNode::ShapePathRenderData::pen
      address = self.uglySide.call(
          'ritual_get_29QQuickShapeSoftwareRenderNode19ShapePathRenderData3'
          'pen',
      )
      from ..QtGui import QPen
      return QPen._cuteInside(address, self)

    @strokeWidth.GET
    def _getStrokeWidth(self) -> float:
      """
      Reads Qt's data member 'float
      QQuickShapeSoftwareRenderNode::ShapePathRenderData::strokeWidth'.
      """
      #  reads the data member float
      #      QQuickShapeSoftwareRenderNode::ShapePathRenderData::strokeWidth
      return self.uglySide.call(
          'ritual_get_29QQuickShapeSoftwareRenderNode19ShapePathRenderData1'
          '1strokeWidth',
      )

    @triangulationScale.GET
    def _getTriangulationScale(self) -> float:
      """
      Reads Qt's data member 'float
      QQuickShapeSoftwareRenderNode::ShapePathRenderData::triangulationScale'.
      """
      #  reads the data member float
      #      QQuickShapeSoftwareRenderNode::ShapePathRenderData::
      #      triangulationScale
      return self.uglySide.call(
          'ritual_get_29QQuickShapeSoftwareRenderNode19ShapePathRenderData1'
          '8triangulationScale',
      )

    @brush.GET
    def _getBrush(self) -> QBrush:
      """
      Reads Qt's data member 'QBrush
      QQuickShapeSoftwareRenderNode::ShapePathRenderData::brush' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQuickShapeSoftwareRenderNode::ShapePathRenderData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QBrush
      #      QQuickShapeSoftwareRenderNode::ShapePathRenderData::brush
      address = self.uglySide.call(
          'ritual_get_29QQuickShapeSoftwareRenderNode19ShapePathRenderData5'
          'brush',
      )
      from ..QtGui import QBrush
      return QBrush._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @path.SET
    def _setPath(self, value: QPainterPath) -> None:
      """
      Writes Qt's data member 'QPainterPath
      QQuickShapeSoftwareRenderNode::ShapePathRenderData::path'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QPainterPath
      if not isinstance(value, QPainterPath):
        raise TypeException('path', value, QPainterPath)
      #  writes the data member QPainterPath
      #      QQuickShapeSoftwareRenderNode::ShapePathRenderData::path
      self.uglySide.call(
          'ritual_set_29QQuickShapeSoftwareRenderNode19ShapePathRenderData4'
          'path',
          self._valueOf(value),
      )

    @pen.SET
    def _setPen(self, value: QPen) -> None:
      """
      Writes Qt's data member 'QPen
      QQuickShapeSoftwareRenderNode::ShapePathRenderData::pen'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QPen
      if not isinstance(value, QPen):
        raise TypeException('pen', value, QPen)
      #  writes the data member QPen
      #      QQuickShapeSoftwareRenderNode::ShapePathRenderData::pen
      self.uglySide.call(
          'ritual_set_29QQuickShapeSoftwareRenderNode19ShapePathRenderData3'
          'pen',
          self._valueOf(value),
      )

    @strokeWidth.SET
    def _setStrokeWidth(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuickShapeSoftwareRenderNode::ShapePathRenderData::strokeWidth'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('strokeWidth', value, int, float)
      #  writes the data member float
      #      QQuickShapeSoftwareRenderNode::ShapePathRenderData::strokeWidth
      self.uglySide.call(
          'ritual_set_29QQuickShapeSoftwareRenderNode19ShapePathRenderData1'
          '1strokeWidth',
          value,
      )

    @triangulationScale.SET
    def _setTriangulationScale(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuickShapeSoftwareRenderNode::ShapePathRenderData::triangulationScale'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('triangulationScale', value, int, float)
      #  writes the data member float
      #      QQuickShapeSoftwareRenderNode::ShapePathRenderData::
      #      triangulationScale
      self.uglySide.call(
          'ritual_set_29QQuickShapeSoftwareRenderNode19ShapePathRenderData1'
          '8triangulationScale',
          value,
      )

    @brush.SET
    def _setBrush(self, value: QBrush) -> None:
      """
      Writes Qt's data member 'QBrush
      QQuickShapeSoftwareRenderNode::ShapePathRenderData::brush'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QBrush
      if not isinstance(value, QBrush):
        raise TypeException('brush', value, QBrush)
      #  writes the data member QBrush
      #      QQuickShapeSoftwareRenderNode::ShapePathRenderData::brush
      self.uglySide.call(
          'ritual_set_29QQuickShapeSoftwareRenderNode19ShapePathRenderData5'
          'brush',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ShapePathRenderData:
      """
      Gives a new QQuickShapeSoftwareRenderNode::ShapePathRenderData made by
      Qt's copy constructor: a C++
      QQuickShapeSoftwareRenderNode::ShapePathRenderData of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickShapeSoftwareRenderNode.ShapePathRenderData(self)

    def __deepcopy__(self, memo: dict) -> ShapePathRenderData:
      """As '__copy__': C++ copies a QQuickShapeSoftwareRenderNode::ShapePathRenderData whole."""
      return QQuickShapeSoftwareRenderNode.ShapePathRenderData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickShapeSoftwareRenderNode::ShapePathRenderData::
      ShapePathRenderData()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshapesoftwarerendernode-shapepathrenderdata.html
      """
      #  QQuickShapeSoftwareRenderNode::ShapePathRenderData::
      #      ShapePathRenderData()
      self._noteCreation(
          QQuickShapeSoftwareRenderNode.ShapePathRenderData,
          lambda: Rituals.callFrom(
              'QtQuickShapes',
              'ritual_ZN29QQuickShapeSoftwareRenderNode19ShapePathRenderDat'
              'aC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuickShapeSoftwareRenderNode.ShapePathRenderData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickShapeSoftwareRenderNode::ShapePathRenderData::
      ShapePathRenderData(const
      QQuickShapeSoftwareRenderNode::ShapePathRenderData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickshapesoftwarerendernode-shapepathrenderdata.html

      Parameters
      ----------

      other : QQuickShapeSoftwareRenderNode.ShapePathRenderData
        Passed on as a value: Qt reads the C++
        QQuickShapeSoftwareRenderNode::ShapePathRenderData, which stays
        Python's own.
      """
      #  QQuickShapeSoftwareRenderNode::ShapePathRenderData::
      #      ShapePathRenderData(const
      #      QQuickShapeSoftwareRenderNode::ShapePathRenderData &other)
      self._noteCreation(
          QQuickShapeSoftwareRenderNode.ShapePathRenderData,
          lambda: Rituals.callFrom(
              'QtQuickShapes',
              'ritual_ZN29QQuickShapeSoftwareRenderNode19ShapePathRenderDat'
              'aC1ERKS0_',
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

  #  Qt's 'QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData>': the
  #  list of QQuickShapeSoftwareRenderNode::ShapePathRenderData, which
  #  'QList[ShapePathRenderData]' gives. It is made here, so that there is
  #  one as soon as there can be a
  #  QQuickShapeSoftwareRenderNode::ShapePathRenderData.
  QList.createSpecialization(
      ShapePathRenderData, 'value',
      make='ritual_list_make_QQuickShapeSoftwareRenderNode__ShapePathRenderData',
      add='ritual_list_add_QQuickShapeSoftwareRenderNode__ShapePathRenderData',
      size='ritual_list_size_QQuickShapeSoftwareRenderNode__ShapePathRenderData',
      at='ritual_list_at_QQuickShapeSoftwareRenderNode__ShapePathRenderData',
      drop='ritual_list_drop_QQuickShapeSoftwareRenderNode__ShapePathRenderData',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapeSoftwareRenderNode'

  #  What C++ makes a QQuickShapeSoftwareRenderNode of, unasked, where a
  #  QQuickShapeSoftwareRenderNode is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQuickShapeSoftwareRenderNode is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQuickShape',)

  #  A C++ QQuickShapeSoftwareRenderNode Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickShapeSoftwareRenderNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickShapeSoftwareRenderNode, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_item = Field()
  m_sp = Field()
  m_boundingRect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.GET
  def _getM_item(self) -> Optional[QQuickShape]:
    """
    Reads Qt's data member 'QQuickShape *
    QQuickShapeSoftwareRenderNode::m_item'.
    """
    #  reads the data member QQuickShape *
    #      QQuickShapeSoftwareRenderNode::m_item
    address = self.uglySide.call(
        'ritual_get_29QQuickShapeSoftwareRenderNode6m_item',
    )
    from . import QQuickShape
    return QQuickShape._cuteAt(address)

  @m_sp.GET
  def _getM_sp(self) -> QList[ShapePathRenderData]:
    """
    Reads Qt's data member
    'QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData>
    QQuickShapeSoftwareRenderNode::m_sp' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickShapeSoftwareRenderNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<ShapePathRenderData>
    #      QQuickShapeSoftwareRenderNode::m_sp
    address = self.uglySide.call(
        'ritual_get_29QQuickShapeSoftwareRenderNode4m_sp',
    )
    return QList[QQuickShapeSoftwareRenderNode.ShapePathRenderData]._cuteInside(address, self)

  @m_boundingRect.GET
  def _getM_boundingRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QQuickShapeSoftwareRenderNode::m_boundingRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickShapeSoftwareRenderNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF
    #      QQuickShapeSoftwareRenderNode::m_boundingRect
    address = self.uglySide.call(
        'ritual_get_29QQuickShapeSoftwareRenderNode14m_boundingRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  def changedStates(self) -> QSGRenderNode.StateFlags:
    """
    Calls Qt's 'StateFlags QQuickShapeSoftwareRenderNode::changedStates()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerendernode.html#changedStates

    Returns
    -------

    QSGRenderNode.StateFlags
      The value standing for the combination Qt gave back.
    """
    #  StateFlags QQuickShapeSoftwareRenderNode::changedStates() const
    ritual = 'ritual_ZNK29QQuickShapeSoftwareRenderNode13changedStatesEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK29QQuickShapeSoftwareRenderNode13changedStatesEv')
    return QSGRenderNode.StateFlags(self.uglySide.call(ritual))

  def flags(self) -> QSGRenderNode.RenderingFlags:
    """
    Calls Qt's 'RenderingFlags QQuickShapeSoftwareRenderNode::flags() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerendernode.html#flags

    Returns
    -------

    QSGRenderNode.RenderingFlags
      The value standing for the combination Qt gave back.
    """
    #  RenderingFlags QQuickShapeSoftwareRenderNode::flags() const
    ritual = 'ritual_ZNK29QQuickShapeSoftwareRenderNode5flagsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK29QQuickShapeSoftwareRenderNode5flagsEv'
    return QSGRenderNode.RenderingFlags(self.uglySide.call(ritual))

  def rect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QQuickShapeSoftwareRenderNode::rect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerendernode.html#rect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QQuickShapeSoftwareRenderNode::rect() const
    ritual = 'ritual_ZNK29QQuickShapeSoftwareRenderNode4rectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK29QQuickShapeSoftwareRenderNode4rectEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.SET
  def _setM_item(self, value: QQuickShape) -> None:
    """
    Writes Qt's data member 'QQuickShape *
    QQuickShapeSoftwareRenderNode::m_item'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickShape
    if not isinstance(value, (QQuickShape, NoneType)):
      raise TypeException('m_item', value, QQuickShape, NoneType)
    #  writes the data member QQuickShape *
    #      QQuickShapeSoftwareRenderNode::m_item
    self.uglySide.call(
        'ritual_set_29QQuickShapeSoftwareRenderNode6m_item',
        self._addressOf(value),
    )

  @m_sp.SET
  def _setM_sp(self, value: QList[ShapePathRenderData]) -> None:
    """
    Writes Qt's data member
    'QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData>
    QQuickShapeSoftwareRenderNode::m_sp'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickShapeSoftwareRenderNode.ShapePathRenderData](value)
    if not isinstance(value, QList[QQuickShapeSoftwareRenderNode.ShapePathRenderData]):
      raise TypeException(
          'm_sp', value, QList[QQuickShapeSoftwareRenderNode.ShapePathRenderData])
    #  writes the data member QList<ShapePathRenderData>
    #      QQuickShapeSoftwareRenderNode::m_sp
    self.uglySide.call(
        'ritual_set_29QQuickShapeSoftwareRenderNode4m_sp',
        self._valueOf(value),
    )

  @m_boundingRect.SET
  def _setM_boundingRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QQuickShapeSoftwareRenderNode::m_boundingRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_boundingRect', value, QRectF)
    #  writes the data member QRectF
    #      QQuickShapeSoftwareRenderNode::m_boundingRect
    self.uglySide.call(
        'ritual_set_29QQuickShapeSoftwareRenderNode14m_boundingRect',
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

  @overload(QQuickShape)
  @overload(NoneType)
  def __init__(self, item: Optional[QQuickShape]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShapeSoftwareRenderNode::QQuickShapeSoftwareRenderNode(QQuickShape
    *item)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerendernode.html

    Parameters
    ----------

    item : Optional[QQuickShape]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickShapeSoftwareRenderNode::QQuickShapeSoftwareRenderNode(
    #      QQuickShape *item)
    self._noteCreation(
        QQuickShapeSoftwareRenderNode, lambda: Rituals.callFrom(
            'QtQuickShapes',
            'ritual_ZN29QQuickShapeSoftwareRenderNodeC1EP11QQuickShape',
            self._addressOf(item),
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

  @overload(QSGRenderNode.RenderState)
  @overload(NoneType)
  def render(self, state: Optional[QSGRenderNode.RenderState]) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderNode::render(const RenderState
    *state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerendernode.html#render

    Parameters
    ----------

    state : Optional[QSGRenderNode.RenderState]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapeSoftwareRenderNode::render(const RenderState *state)
    ritual = (
        'ritual_ZN29QQuickShapeSoftwareRenderNode6renderEPKN13QSGRenderNode'
        '11RenderStateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QQuickShapeSoftwareRenderNode6renderEPKN13QSGRend'
          'erNode11RenderStateE')
    self.uglySide.call(ritual, self._addressOf(state))

  def releaseResources(self) -> None:
    """
    Calls Qt's 'void QQuickShapeSoftwareRenderNode::releaseResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesoftwarerendernode.html
    """
    #  void QQuickShapeSoftwareRenderNode::releaseResources()
    ritual = 'ritual_ZN29QQuickShapeSoftwareRenderNode16releaseResourcesEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QQuickShapeSoftwareRenderNode16releaseResourcesEv')
    self.uglySide.call(ritual)
