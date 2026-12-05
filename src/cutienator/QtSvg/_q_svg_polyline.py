"""
QSvgPolyline binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvggraphics_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSvgPolyline to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSvgNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF
  from ..QtGui import QPainter, QPolygonF
  from . import QSvgExtraStates
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QPolygonF = WAIT['QPolygonF']
  QSvgExtraStates = WAIT['QSvgExtraStates']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgPolyline(QSvgNode):
  """
  The cute side of Qt's QSvgPolyline: a plain Python object standing in front
  of one C++ QSvgPolyline.

  It is built on the cute 'QSvgNode', as Qt's QSvgPolyline is built on Qt's
  QSvgNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgPolyline that has a ritual and that Python can
  call so far, 8 names in all: 'separateFillStroke', 'drawCommand', 'type',
  'internalFastBounds', 'internalBounds', 'decoratedInternalBounds',
  'requiresGroupRendering', 'polygon'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QSvgPolyline that Python can read
  are attributes, 1 in all: 'm_poly'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgPolyline::~QSvgPolyline()': the destructor: Python never
    removes a C++ QSvgPolyline.

  What to expect
  --------------

  - The C++ QSvgPolyline is created at the first use, not by
    'QSvgPolyline(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgPolyline.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgPolyline'

  #  A C++ QSvgPolyline Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgPolyline'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgPolyline, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_poly = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_poly.GET
  def _getM_poly(self) -> QPolygonF:
    """
    Reads Qt's data member 'QPolygonF QSvgPolyline::m_poly' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgPolyline. It keeps this object alive while it is held.
    """
    #  reads the data member QPolygonF QSvgPolyline::m_poly
    address = self.uglySide.call('ritual_get_12QSvgPolyline6m_poly')
    from ..QtGui import QPolygonF
    return QPolygonF._cuteInside(address, self)

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def separateFillStroke(
      self,
      a0: Optional[QPainter],
      a1: QSvgExtraStates,
  ) -> bool:
    """
    Calls Qt's 'bool QSvgPolyline::separateFillStroke(const QPainter *a0,
    const QSvgExtraStates &a1) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgpolyline.html#separateFillStroke

    Parameters
    ----------

    a0 : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : QSvgExtraStates
      Passed on as a value: Qt reads the C++ QSvgExtraStates, which stays
      Python's own.
    """
    #  bool QSvgPolyline::separateFillStroke(const QPainter *a0, const
    #      QSvgExtraStates &a1) const
    ritual = (
        'ritual_ZNK12QSvgPolyline18separateFillStrokeEPK8QPainterRK15QSvgEx'
        'traStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK12QSvgPolyline18separateFillStrokeEPK8QPainterRK15'
          'QSvgExtraStates')
    return self.uglySide.call(ritual, self._addressOf(a0), self._valueOf(a1))

  def type(self) -> QSvgNode.Type:
    """
    Calls Qt's 'Type QSvgPolyline::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpolyline.html#type

    Returns
    -------

    QSvgNode.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSvgNode.Type(number)'
      gives.
    """
    #  Type QSvgPolyline::type() const
    ritual = 'ritual_ZNK12QSvgPolyline4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QSvgPolyline4typeEv'
    return QSvgNode.Type(self.uglySide.call(ritual))

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def internalFastBounds(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgPolyline::internalFastBounds(QPainter *p,
    QSvgExtraStates &states) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgpolyline.html#internalFastBounds

    Parameters
    ----------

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
    #  QRectF QSvgPolyline::internalFastBounds(QPainter *p, QSvgExtraStates
    #      &states) const
    ritual = (
        'ritual_ZNK12QSvgPolyline18internalFastBoundsEP8QPainterR15QSvgExtr'
        'aStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK12QSvgPolyline18internalFastBoundsEP8QPainterR15QS'
          'vgExtraStates')
    address = self.uglySide.call(
        ritual, self._addressOf(p), self._addressOf(states),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def internalBounds(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgPolyline::internalBounds(QPainter *p,
    QSvgExtraStates &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpolyline.html#internalBounds

    Parameters
    ----------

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
    #  QRectF QSvgPolyline::internalBounds(QPainter *p, QSvgExtraStates
    #      &states) const
    ritual = (
        'ritual_ZNK12QSvgPolyline14internalBoundsEP8QPainterR15QSvgExtraSta'
        'tes')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK12QSvgPolyline14internalBoundsEP8QPainterR15QSvgEx'
          'traStates')
    address = self.uglySide.call(
        ritual, self._addressOf(p), self._addressOf(states),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QPainter, QSvgExtraStates, QSvgNode.BoundsMode)
  @overload(NoneType, QSvgExtraStates, QSvgNode.BoundsMode)
  def internalBounds(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
      mode: QSvgNode.BoundsMode,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgPolyline::internalBounds(QPainter *p,
    QSvgExtraStates &states, BoundsMode mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpolyline.html#internalBounds

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    mode : QSvgNode.BoundsMode
      Passed on as its number.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgPolyline::internalBounds(QPainter *p, QSvgExtraStates
    #      &states, BoundsMode mode) const
    address = self.uglySide.call(
        'ritual_ZNK12QSvgPolyline14internalBoundsEP8QPainterR15QSvgExtraSta'
        'tesN8QSvgNode10BoundsModeE',
        self._addressOf(p), self._addressOf(states), mode.value,
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def decoratedInternalBounds(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgPolyline::decoratedInternalBounds(QPainter *p,
    QSvgExtraStates &states) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgpolyline.html#decoratedInternalBounds

    Parameters
    ----------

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
    #  QRectF QSvgPolyline::decoratedInternalBounds(QPainter *p,
    #      QSvgExtraStates &states) const
    ritual = (
        'ritual_ZNK12QSvgPolyline23decoratedInternalBoundsEP8QPainterR15QSv'
        'gExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK12QSvgPolyline23decoratedInternalBoundsEP8QPainter'
          'R15QSvgExtraStates')
    address = self.uglySide.call(
        ritual, self._addressOf(p), self._addressOf(states),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def requiresGroupRendering(self) -> bool:
    """
    Calls Qt's 'bool QSvgPolyline::requiresGroupRendering() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgpolyline.html#requiresGroupRendering
    """
    #  bool QSvgPolyline::requiresGroupRendering() const
    ritual = 'ritual_ZNK12QSvgPolyline22requiresGroupRenderingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QSvgPolyline22requiresGroupRenderingEv'
    return self.uglySide.call(ritual)

  def polygon(self) -> QPolygonF:
    """
    Calls Qt's 'const QPolygonF &QSvgPolyline::polygon() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpolyline.html#polygon

    Returns
    -------

    QPolygonF
      A new cute QPolygonF around the copy Qt gave back. Python owns it.
    """
    #  const QPolygonF &QSvgPolyline::polygon() const
    address = self.uglySide.call('ritual_ZNK12QSvgPolyline7polygonEv')
    from ..QtGui import QPolygonF
    return QPolygonF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_poly.SET
  def _setM_poly(self, value: QPolygonF) -> None:
    """
    Writes Qt's data member 'QPolygonF QSvgPolyline::m_poly'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPolygonF
    if not isinstance(value, QPolygonF):
      raise TypeException('m_poly', value, QPolygonF)
    #  writes the data member QPolygonF QSvgPolyline::m_poly
    self.uglySide.call(
        'ritual_set_12QSvgPolyline6m_poly', self._valueOf(value),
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

  @overload(QSvgNode, QPolygonF)
  @overload(NoneType, QPolygonF)
  def __init__(self, parent: Optional[QSvgNode], poly: QPolygonF) -> None:
    """
    Notes what was given, for Qt's 'QSvgPolyline::QSvgPolyline(QSvgNode
    *parent, const QPolygonF &poly)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpolyline.html#QSvgPolyline

    Parameters
    ----------

    parent : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    poly : QPolygonF
      Passed on as a value: Qt reads the C++ QPolygonF, which stays Python's
      own.
    """
    #  QSvgPolyline::QSvgPolyline(QSvgNode *parent, const QPolygonF &poly)
    self._noteCreation(QSvgPolyline, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN12QSvgPolylineC1EP8QSvgNodeRK9QPolygonF',
        self._addressOf(parent), self._valueOf(poly),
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
    Calls Qt's 'void QSvgPolyline::drawCommand(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpolyline.html#drawCommand

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgPolyline::drawCommand(QPainter *p, QSvgExtraStates &states)
    ritual = (
        'ritual_ZN12QSvgPolyline11drawCommandEP8QPainterR15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QSvgPolyline11drawCommandEP8QPainterR15QSvgExtraS'
          'tates')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))
