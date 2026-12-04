"""
QtGraphicsAnchorLayout::AnchorVertex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsanchorlayout_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QtGraphicsAnchorLayout::AnchorVertex to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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
from ..QtCore import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QGraphicsLayoutItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsLayoutItem = WAIT['QGraphicsLayoutItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AnchorVertex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtGraphicsAnchorLayout::AnchorVertex: a plain Python
  object standing in front of one C++ QtGraphicsAnchorLayout::AnchorVertex.

  C++ hands a QtGraphicsAnchorLayout::AnchorVertex around as a copy, so every
  C++ QtGraphicsAnchorLayout::AnchorVertex behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QtGraphicsAnchorLayout::AnchorVertex that has a
  ritual and that Python can call so far, 1 name in all: 'toString'. It can
  be made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QtGraphicsAnchorLayout::AnchorVertex that Python can read are attributes, 3
  in all: 'm_item', 'm_edge', 'distance'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtGraphicsAnchorLayout::AnchorVertex::~AnchorVertex()': the
    destructor: Python removes its C++ QtGraphicsAnchorLayout::AnchorVertex
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QtGraphicsAnchorLayout::AnchorVertex is created at the first use,
    not by 'QtGraphicsAnchorLayout::AnchorVertex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtGraphicsAnchorLayout::AnchorVertex back gives a
    copy the ritual made for Python, in a new cute
    QtGraphicsAnchorLayout::AnchorVertex.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtGraphicsAnchorLayout::AnchorVertex'

  #  A C++ QtGraphicsAnchorLayout::AnchorVertex Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtGraphicsAnchorLayout_AnchorVertex'

  #  The functions Qt calls itself that QtGraphicsAnchorLayout::AnchorVertex
  #  is the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'toString': (
          ('_ZNK22QtGraphicsAnchorLayout12AnchorVertex8toStringEv',
           ('address', 'text', ''),
           ()),
      ),
  }

  #  Qt's '~QtGraphicsAnchorLayout::AnchorVertex()'. Naming it makes this a
  #  value class: Python owns every C++ QtGraphicsAnchorLayout::AnchorVertex
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QtGraphicsAnchorLayout12AnchorVertexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtGraphicsAnchorLayout::AnchorVertex, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_item = Field()
  m_edge = Field()
  distance = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.GET
  def _getM_item(self) -> Optional[QGraphicsLayoutItem]:
    """
    Reads Qt's data member 'QGraphicsLayoutItem *
    QtGraphicsAnchorLayout::AnchorVertex::m_item'.
    """
    #  reads the data member QGraphicsLayoutItem *
    #      QtGraphicsAnchorLayout::AnchorVertex::m_item
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout12AnchorVertex6m_item',
    )
    from . import QGraphicsLayoutItem
    return QGraphicsLayoutItem._cuteAt(address)

  @m_edge.GET
  def _getM_edge(self) -> Qt.AnchorPoint:
    """
    Reads Qt's data member 'Qt::AnchorPoint
    QtGraphicsAnchorLayout::AnchorVertex::m_edge'.
    """
    #  reads the data member Qt::AnchorPoint
    #      QtGraphicsAnchorLayout::AnchorVertex::m_edge
    return Qt.AnchorPoint(self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout12AnchorVertex6m_edge',
    ))

  @distance.GET
  def _getDistance(self) -> float:
    """
    Reads Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorVertex::distance'.
    """
    #  reads the data member qreal
    #      QtGraphicsAnchorLayout::AnchorVertex::distance
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout12AnchorVertex8distance',
    )

  def toString(self) -> str:
    """
    Calls Qt's 'QString QtGraphicsAnchorLayout::AnchorVertex::toString()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgraphicsanchorlayout-anchorvertex.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QtGraphicsAnchorLayout::AnchorVertex::toString() const
    ritual = 'ritual_ZNK22QtGraphicsAnchorLayout12AnchorVertex8toStringEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK22QtGraphicsAnchorLayout12AnchorVertex8toStringEv')
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.SET
  def _setM_item(self, value: QGraphicsLayoutItem) -> None:
    """
    Writes Qt's data member 'QGraphicsLayoutItem *
    QtGraphicsAnchorLayout::AnchorVertex::m_item'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QGraphicsLayoutItem
    if not isinstance(value, (QGraphicsLayoutItem, NoneType)):
      raise TypeException('m_item', value, QGraphicsLayoutItem, NoneType)
    #  writes the data member QGraphicsLayoutItem *
    #      QtGraphicsAnchorLayout::AnchorVertex::m_item
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout12AnchorVertex6m_item',
        self._addressOf(value, 'QGraphicsLayoutItem'),
    )

  @m_edge.SET
  def _setM_edge(self, value: Qt.AnchorPoint) -> None:
    """
    Writes Qt's data member 'Qt::AnchorPoint
    QtGraphicsAnchorLayout::AnchorVertex::m_edge'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.AnchorPoint):
      raise TypeException('m_edge', value, Qt.AnchorPoint)
    #  writes the data member Qt::AnchorPoint
    #      QtGraphicsAnchorLayout::AnchorVertex::m_edge
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout12AnchorVertex6m_edge',
        value.value,
    )

  @distance.SET
  def _setDistance(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorVertex::distance'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('distance', value, int, float)
    #  writes the data member qreal
    #      QtGraphicsAnchorLayout::AnchorVertex::distance
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout12AnchorVertex8distance', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AnchorVertex:
    """
    Gives a new QtGraphicsAnchorLayout::AnchorVertex made by Qt's copy
    constructor: a C++ QtGraphicsAnchorLayout::AnchorVertex of its own, which
    Python owns, holding what this one holds.
    """
    return AnchorVertex(self)

  def __deepcopy__(self, memo: dict) -> AnchorVertex:
    """As '__copy__': C++ copies a QtGraphicsAnchorLayout::AnchorVertex whole."""
    return AnchorVertex(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QGraphicsLayoutItem, Qt.AnchorPoint)
  @overload(NoneType, Qt.AnchorPoint)
  def __init__(
      self,
      item: Optional[QGraphicsLayoutItem],
      edge: Qt.AnchorPoint,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QtGraphicsAnchorLayout::AnchorVertex::AnchorVertex(QGraphicsLayoutItem
    *item, Qt::AnchorPoint edge)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgraphicsanchorlayout-anchorvertex.html

    Parameters
    ----------

    item : Optional[QGraphicsLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    edge : Qt.AnchorPoint
      Passed on as its number.
    """
    #  QtGraphicsAnchorLayout::AnchorVertex::AnchorVertex(QGraphicsLayoutItem
    #      *item, Qt::AnchorPoint edge)
    self._noteCreation(AnchorVertex, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN22QtGraphicsAnchorLayout12AnchorVertexC1EP19QGraphicsLayo'
        'utItemN2Qt11AnchorPointE',
        self._addressOf(item, 'QGraphicsLayoutItem'), edge.value))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtGraphicsAnchorLayout::AnchorVertex::AnchorVertex()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgraphicsanchorlayout-anchorvertex.html
    """
    #  QtGraphicsAnchorLayout::AnchorVertex::AnchorVertex()
    self._noteCreation(AnchorVertex, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QtGraphicsAnchorLayout12AnchorVertexC1Ev'))

  @overload(THIS)
  def __init__(self, other: AnchorVertex) -> None:
    """
    Notes what was given, for Qt's
    'QtGraphicsAnchorLayout::AnchorVertex::AnchorVertex(const
    QtGraphicsAnchorLayout::AnchorVertex &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgraphicsanchorlayout-anchorvertex.html

    Parameters
    ----------

    other : AnchorVertex
      Passed on as a value: Qt reads the C++
      QtGraphicsAnchorLayout::AnchorVertex, which stays Python's own.
    """
    #  QtGraphicsAnchorLayout::AnchorVertex::AnchorVertex(const
    #      QtGraphicsAnchorLayout::AnchorVertex &other)
    self._noteCreation(AnchorVertex, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN22QtGraphicsAnchorLayout12AnchorVertexC1ERKS0_',
        self._valueOf(other)))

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


#  Qt's 'QList<QtGraphicsAnchorLayout::AnchorVertex *>': the list of
#  QtGraphicsAnchorLayout::AnchorVertex, which 'QList[AnchorVertex]' gives.
#  It is made here, so that there is one as soon as there can be a
#  QtGraphicsAnchorLayout::AnchorVertex.
QList.createKind(
    AnchorVertex, 'address',
    make='ritual_list_make_QtGraphicsAnchorLayout__AnchorVertex_ptr',
    add='ritual_list_add_QtGraphicsAnchorLayout__AnchorVertex_ptr',
    size='ritual_list_size_QtGraphicsAnchorLayout__AnchorVertex_ptr',
    at='ritual_list_at_QtGraphicsAnchorLayout__AnchorVertex_ptr',
    drop='ritual_list_drop_QtGraphicsAnchorLayout__AnchorVertex_ptr',
)
