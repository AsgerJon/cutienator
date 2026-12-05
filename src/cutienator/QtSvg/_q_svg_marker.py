"""
QSvgMarker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstructure_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSvgMarker to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QSvgNode, QSvgSymbolLike

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QRectF
  from ..QtGui import QPainter
  from . import QSvgExtraStates
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QSvgExtraStates = WAIT['QSvgExtraStates']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgMarker(QSvgSymbolLike):
  """
  The cute side of Qt's QSvgMarker: a plain Python object standing in front
  of one C++ QSvgMarker.

  It is built on the cute 'QSvgSymbolLike', as Qt's QSvgMarker is built on
  Qt's QSvgSymbolLike, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgMarker that has a ritual and that Python can
  call so far, 8 names in all: 'drawCommand', 'drawMarkersForNode',
  'markersBoundsForNode', 'orientation', 'orientationAngle', 'markerUnits',
  'type', 'drawHelper'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QSvgMarker that Python can read are attributes, 3
  in all: 'm_orientation', 'm_orientationAngle', 'm_markerUnits'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgMarker::~QSvgMarker()': the destructor: Python never removes a
    C++ QSvgMarker.

  What to expect
  --------------

  - The C++ QSvgMarker is created at the first use, not by 'QSvgMarker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgMarker.
  """

  #  The enums Qt writes inside QSvgMarker, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class MarkerUnits(CuteNum, scoped=True):
    """
    The enum 'QSvgMarker::MarkerUnits' of Qt, with the 2 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    StrokeWidth = Kee[int](0)
    UserSpaceOnUse = Kee[int](1)

  class Orientation(CuteNum, scoped=True):
    """
    The enum 'QSvgMarker::Orientation' of Qt, with the 3 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Auto = Kee[int](0)
    AutoStartReverse = Kee[int](1)
    Value = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSvgNode, QPainter, QSvgExtraStates)
  @overload(QSvgNode, NoneType, QSvgExtraStates)
  @overload(NoneType, QPainter, QSvgExtraStates)
  @overload(NoneType, NoneType, QSvgExtraStates)
  def drawMarkersForNode(
      node: Optional[QSvgNode],
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgMarker::drawMarkersForNode(QSvgNode *node, QPainter
    *p, QSvgExtraStates &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmarker.html#drawMarkersForNode

    Parameters
    ----------

    node : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgMarker::drawMarkersForNode(QSvgNode *node, QPainter *p,
    #      QSvgExtraStates &states)
    Rituals.callFrom(
        'QtSvg',
        'ritual_ZN10QSvgMarker18drawMarkersForNodeEP8QSvgNodeP8QPainterR15Q'
        'SvgExtraStates',
        CuteMixin._addressOf(node), CuteMixin._addressOf(p),
        CuteMixin._addressOf(states),
    )

  @staticmethod
  @overload(QSvgNode, QPainter, QSvgExtraStates)
  @overload(QSvgNode, NoneType, QSvgExtraStates)
  @overload(NoneType, QPainter, QSvgExtraStates)
  @overload(NoneType, NoneType, QSvgExtraStates)
  def markersBoundsForNode(
      node: Optional[QSvgNode],
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgMarker::markersBoundsForNode(const QSvgNode *node,
    QPainter *p, QSvgExtraStates &states)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgmarker.html#markersBoundsForNode

    Parameters
    ----------

    node : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgMarker::markersBoundsForNode(const QSvgNode *node, QPainter
    #      *p, QSvgExtraStates &states)
    address = Rituals.callFrom(
        'QtSvg',
        'ritual_ZN10QSvgMarker20markersBoundsForNodeEPK8QSvgNodeP8QPainterR'
        '15QSvgExtraStates',
        CuteMixin._addressOf(node), CuteMixin._addressOf(p),
        CuteMixin._addressOf(states),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @staticmethod
  @overload(QSvgNode, QPainter, QSvgExtraStates)
  @overload(QSvgNode, NoneType, QSvgExtraStates)
  @overload(NoneType, QPainter, QSvgExtraStates)
  @overload(NoneType, NoneType, QSvgExtraStates)
  @overload(QSvgNode, QPainter, QSvgExtraStates, QRectF)
  @overload(QSvgNode, QPainter, QSvgExtraStates, NoneType)
  @overload(QSvgNode, NoneType, QSvgExtraStates, QRectF)
  @overload(QSvgNode, NoneType, QSvgExtraStates, NoneType)
  @overload(NoneType, QPainter, QSvgExtraStates, QRectF)
  @overload(NoneType, QPainter, QSvgExtraStates, NoneType)
  @overload(NoneType, NoneType, QSvgExtraStates, QRectF)
  @overload(NoneType, NoneType, QSvgExtraStates, NoneType)
  def drawHelper(
      node: Optional[QSvgNode],
      p: Optional[QPainter],
      states: QSvgExtraStates,
      boundingRect: Optional[QRectF] = None,
  ) -> None:
    """
    Calls Qt's 'void QSvgMarker::drawHelper(const QSvgNode *node, QPainter
    *p, QSvgExtraStates &states, QRectF *boundingRect)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmarker.html#drawHelper

    Parameters
    ----------

    node : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    boundingRect : Optional[QRectF]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QSvgMarker::drawHelper(const QSvgNode *node, QPainter *p,
    #      QSvgExtraStates &states, QRectF *boundingRect)
    Rituals.callFrom(
        'QtSvg',
        'ritual_ZN10QSvgMarker10drawHelperEPK8QSvgNodeP8QPainterR15QSvgExtr'
        'aStatesP6QRectF',
        CuteMixin._addressOf(node), CuteMixin._addressOf(p),
        CuteMixin._addressOf(states), CuteMixin._addressOf(boundingRect),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgMarker'

  #  A C++ QSvgMarker Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgMarker'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgMarker, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_orientation = Field()
  m_orientationAngle = Field()
  m_markerUnits = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_orientation.GET
  def _getM_orientation(self) -> Orientation:
    """
    Reads Qt's data member 'QSvgMarker::Orientation
    QSvgMarker::m_orientation'.
    """
    #  reads the data member Orientation QSvgMarker::m_orientation
    return QSvgMarker.Orientation(self.uglySide.call(
        'ritual_get_10QSvgMarker13m_orientation',
    ))

  @m_orientationAngle.GET
  def _getM_orientationAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgMarker::m_orientationAngle'.
    """
    #  reads the data member qreal QSvgMarker::m_orientationAngle
    return self.uglySide.call('ritual_get_10QSvgMarker18m_orientationAngle')

  @m_markerUnits.GET
  def _getM_markerUnits(self) -> MarkerUnits:
    """
    Reads Qt's data member 'QSvgMarker::MarkerUnits
    QSvgMarker::m_markerUnits'.
    """
    #  reads the data member MarkerUnits QSvgMarker::m_markerUnits
    return QSvgMarker.MarkerUnits(self.uglySide.call(
        'ritual_get_10QSvgMarker13m_markerUnits',
    ))

  def orientation(self) -> Orientation:
    """
    Calls Qt's 'Orientation QSvgMarker::orientation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmarker.html#orientation

    Returns
    -------

    Orientation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Orientation(number)'
      gives.
    """
    #  Orientation QSvgMarker::orientation() const
    return QSvgMarker.Orientation(self.uglySide.call(
        'ritual_ZNK10QSvgMarker11orientationEv',
    ))

  def orientationAngle(self) -> float:
    """
    Calls Qt's 'qreal QSvgMarker::orientationAngle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmarker.html#orientationAngle
    """
    #  qreal QSvgMarker::orientationAngle() const
    return self.uglySide.call('ritual_ZNK10QSvgMarker16orientationAngleEv')

  def markerUnits(self) -> MarkerUnits:
    """
    Calls Qt's 'MarkerUnits QSvgMarker::markerUnits() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmarker.html#markerUnits

    Returns
    -------

    MarkerUnits
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'MarkerUnits(number)'
      gives.
    """
    #  MarkerUnits QSvgMarker::markerUnits() const
    return QSvgMarker.MarkerUnits(self.uglySide.call(
        'ritual_ZNK10QSvgMarker11markerUnitsEv',
    ))

  def type(self) -> QSvgNode.Type:
    """
    Calls Qt's 'Type QSvgMarker::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmarker.html#type

    Returns
    -------

    QSvgNode.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSvgNode.Type(number)'
      gives.
    """
    #  Type QSvgMarker::type() const
    ritual = 'ritual_ZNK10QSvgMarker4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QSvgMarker4typeEv'
    return QSvgNode.Type(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_orientation.SET
  def _setM_orientation(self, value: Orientation) -> None:
    """
    Writes Qt's data member 'QSvgMarker::Orientation
    QSvgMarker::m_orientation'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QSvgMarker.Orientation):
      raise TypeException('m_orientation', value, QSvgMarker.Orientation)
    #  writes the data member Orientation QSvgMarker::m_orientation
    self.uglySide.call('ritual_set_10QSvgMarker13m_orientation', value.value)

  @m_orientationAngle.SET
  def _setM_orientationAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgMarker::m_orientationAngle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_orientationAngle', value, int, float)
    #  writes the data member qreal QSvgMarker::m_orientationAngle
    self.uglySide.call('ritual_set_10QSvgMarker18m_orientationAngle', value)

  @m_markerUnits.SET
  def _setM_markerUnits(self, value: MarkerUnits) -> None:
    """
    Writes Qt's data member 'QSvgMarker::MarkerUnits
    QSvgMarker::m_markerUnits'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QSvgMarker.MarkerUnits):
      raise TypeException('m_markerUnits', value, QSvgMarker.MarkerUnits)
    #  writes the data member MarkerUnits QSvgMarker::m_markerUnits
    self.uglySide.call('ritual_set_10QSvgMarker13m_markerUnits', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      QSvgNode, QRectF, QRectF, QPointF, QSvgSymbolLike.PreserveAspectRatios,
      QSvgSymbolLike.Overflow, Orientation, float, MarkerUnits,
  )
  @overload(
      NoneType, QRectF, QRectF, QPointF, QSvgSymbolLike.PreserveAspectRatios,
      QSvgSymbolLike.Overflow, Orientation, float, MarkerUnits,
  )
  def __init__(
      self,
      parent: Optional[QSvgNode],
      bounds: QRectF,
      viewBox: QRectF,
      refP: QPointF,
      pAspectRatios: QSvgSymbolLike.PreserveAspectRatios,
      overflow: QSvgSymbolLike.Overflow,
      orientation: Orientation,
      orientationAngle: float,
      markerUnits: MarkerUnits,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSvgMarker::QSvgMarker(QSvgNode *parent,
    QRectF bounds, QRectF viewBox, QPointF refP,
    QSvgSymbolLike::PreserveAspectRatios pAspectRatios,
    QSvgSymbolLike::Overflow overflow, Orientation orientation, qreal
    orientationAngle, MarkerUnits markerUnits)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmarker.html#QSvgMarker

    Parameters
    ----------

    parent : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bounds : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    viewBox : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    refP : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    pAspectRatios : QSvgSymbolLike.PreserveAspectRatios
      Passed on as its number.

    overflow : QSvgSymbolLike.Overflow
      Passed on as its number.

    orientation : Orientation
      Passed on as its number.

    orientationAngle : float
      Passed on as it is.

    markerUnits : MarkerUnits
      Passed on as its number.
    """
    #  QSvgMarker::QSvgMarker(QSvgNode *parent, QRectF bounds, QRectF
    #      viewBox, QPointF refP, QSvgSymbolLike::PreserveAspectRatios
    #      pAspectRatios, QSvgSymbolLike::Overflow overflow, Orientation
    #      orientation, qreal orientationAngle, MarkerUnits markerUnits)
    self._noteCreation(QSvgMarker, lambda: Rituals.callFrom(
        'QtSvg',
        'ritual_ZN10QSvgMarkerC1EP8QSvgNode6QRectFS2_7QPointF6QFlagsIN14QSv'
        'gSymbolLike19PreserveAspectRatioEENS5_8OverflowENS_11OrientationEd'
        'NS_11MarkerUnitsE',
        self._addressOf(parent), self._valueOf(bounds),
        self._valueOf(viewBox), self._valueOf(refP, 'QPointF'),
        pAspectRatios.value, overflow.value, orientation.value,
        orientationAngle, markerUnits.value,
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

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def drawCommand(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgMarker::drawCommand(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmarker.html#drawCommand

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgMarker::drawCommand(QPainter *p, QSvgExtraStates &states)
    ritual = (
        'ritual_ZN10QSvgMarker11drawCommandEP8QPainterR15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QSvgMarker11drawCommandEP8QPainterR15QSvgExtraSta'
          'tes')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))
