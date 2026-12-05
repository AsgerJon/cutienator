"""
ChartBackground binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/chartbackground_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means ChartBackground to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtWidgets import QGraphicsItem, QGraphicsRectItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QPainter
  from ..QtWidgets import QStyleOptionGraphicsItem, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QStyleOptionGraphicsItem = WAIT['QStyleOptionGraphicsItem']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ChartBackground(QGraphicsRectItem):
  """
  The cute side of Qt's ChartBackground: a plain Python object standing in
  front of one C++ ChartBackground.

  It is built on the cute 'QGraphicsRectItem', as Qt's ChartBackground is
  built on Qt's QGraphicsRectItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's ChartBackground that has a ritual and that Python
  can call so far, 5 names in all: 'setDiameter', 'diameter',
  'setDropShadowEnabled', 'isDropShadowEnabled', 'paint'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's ChartBackground
  that Python can read are attributes, 2 in all: 'm_diameter',
  'm_dropShadow'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ChartBackground::~ChartBackground()': the destructor: Python never
    removes a C++ ChartBackground.

  What to expect
  --------------

  - The C++ ChartBackground is created at the first use, not by
    'ChartBackground(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ ChartBackground.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ChartBackground'

  #  What C++ makes a ChartBackground of, unasked, where a ChartBackground is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a ChartBackground is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QGraphicsItem',)

  #  A C++ ChartBackground Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_ChartBackground'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ChartBackground, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_diameter = Field()
  m_dropShadow = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_diameter.GET
  def _getM_diameter(self) -> float:
    """
    Reads Qt's data member 'qreal ChartBackground::m_diameter'.
    """
    #  reads the data member qreal ChartBackground::m_diameter
    return self.uglySide.call('ritual_get_15ChartBackground10m_diameter')

  @m_dropShadow.GET
  def _getM_dropShadow(self) -> Optional[QGraphicsDropShadowEffect]:
    """
    Reads Qt's data member 'QGraphicsDropShadowEffect *
    ChartBackground::m_dropShadow'.
    """
    #  reads the data member QGraphicsDropShadowEffect *
    #      ChartBackground::m_dropShadow
    address = self.uglySide.call(
        'ritual_get_15ChartBackground12m_dropShadow',
    )
    from ..QtWidgets import QGraphicsDropShadowEffect
    return QGraphicsDropShadowEffect._cuteAt(address)

  def diameter(self) -> float:
    """
    Calls Qt's 'qreal ChartBackground::diameter() const'.

    Qt's own words: https://doc.qt.io/qt-6/chartbackground.html#diameter
    """
    #  qreal ChartBackground::diameter() const
    return self.uglySide.call('ritual_ZNK15ChartBackground8diameterEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_diameter.SET
  def _setM_diameter(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal ChartBackground::m_diameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_diameter', value, int, float)
    #  writes the data member qreal ChartBackground::m_diameter
    self.uglySide.call('ritual_set_15ChartBackground10m_diameter', value)

  @m_dropShadow.SET
  def _setM_dropShadow(self, value: QGraphicsDropShadowEffect) -> None:
    """
    Writes Qt's data member 'QGraphicsDropShadowEffect *
    ChartBackground::m_dropShadow'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtWidgets import QGraphicsDropShadowEffect
    if not isinstance(value, (QGraphicsDropShadowEffect, NoneType)):
      raise TypeException(
          'm_dropShadow', value, QGraphicsDropShadowEffect, NoneType)
    #  writes the data member QGraphicsDropShadowEffect *
    #      ChartBackground::m_dropShadow
    self.uglySide.call(
        'ritual_set_15ChartBackground12m_dropShadow', self._addressOf(value),
    )

  @overload(float)
  def setDiameter(self, diameter: float) -> None:
    """
    Calls Qt's 'void ChartBackground::setDiameter(qreal diameter)'.

    Qt's own words: https://doc.qt.io/qt-6/chartbackground.html#setDiameter

    Parameters
    ----------

    diameter : float
      Passed on as it is.
    """
    #  void ChartBackground::setDiameter(qreal diameter)
    self.uglySide.call('ritual_ZN15ChartBackground11setDiameterEd', diameter)

  @overload(bool)
  def setDropShadowEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void ChartBackground::setDropShadowEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/chartbackground.html#setDropShadowEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void ChartBackground::setDropShadowEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN15ChartBackground20setDropShadowEnabledEb', enabled,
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

  @overload()
  @overload(QGraphicsItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QGraphicsItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'ChartBackground::ChartBackground(QGraphicsItem *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/chartbackground.html#ChartBackground

    Parameters
    ----------

    parent : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  ChartBackground::ChartBackground(QGraphicsItem *parent)
    self._noteCreation(ChartBackground, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN15ChartBackgroundC1EP13QGraphicsItem',
        self._addressOf(parent, 'QGraphicsItem'),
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

  def isDropShadowEnabled(self) -> bool:
    """
    Calls Qt's 'bool ChartBackground::isDropShadowEnabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/chartbackground.html#isDropShadowEnabled
    """
    #  bool ChartBackground::isDropShadowEnabled()
    return self.uglySide.call(
        'ritual_ZN15ChartBackground19isDropShadowEnabledEv',
    )

  @overload(QPainter, QStyleOptionGraphicsItem, QWidget)
  @overload(QPainter, QStyleOptionGraphicsItem, NoneType)
  @overload(QPainter, NoneType, QWidget)
  @overload(QPainter, NoneType, NoneType)
  @overload(NoneType, QStyleOptionGraphicsItem, QWidget)
  @overload(NoneType, QStyleOptionGraphicsItem, NoneType)
  @overload(NoneType, NoneType, QWidget)
  @overload(NoneType, NoneType, NoneType)
  def paint(
      self,
      painter: Optional[QPainter],
      option: Optional[QStyleOptionGraphicsItem],
      widget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void ChartBackground::paint(QPainter *painter, const
    QStyleOptionGraphicsItem *option, QWidget *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/chartbackground.html#paint

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    option : Optional[QStyleOptionGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void ChartBackground::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    ritual = (
        'ritual_ZN15ChartBackground5paintEP8QPainterPK24QStyleOptionGraphic'
        'sItemP7QWidget')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15ChartBackground5paintEP8QPainterPK24QStyleOptionG'
          'raphicsItemP7QWidget')
    self.uglySide.call(
        ritual,
        self._addressOf(painter), self._addressOf(option),
        self._addressOf(widget),
    )
