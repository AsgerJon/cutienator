"""
QQuickRectangleShapePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapesDesignHelpers/6.12.0/QtQuickShapesDesignHelpers/private/qquickrectangleshape_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickRectangleShapePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtQml import QQml
from . import QQuickRectangleShape

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickRectangleShapePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickRectangleShapePrivate: a plain Python object
  standing in front of one C++ QQuickRectangleShapePrivate.

  What exists
  -----------

  Every function of Qt's QQuickRectangleShapePrivate that has a ritual and
  that Python can call so far, 12 names in all: 'q_func', 'get',
  'setTopLeftRadius', 'setTopRightRadius', 'setBottomLeftRadius',
  'setBottomRightRadius', 'setTopLeftBevel', 'setTopRightBevel',
  'setBottomLeftBevel', 'setBottomRightBevel', 'maybeUpdateElements',
  'calculateIndependentRadii'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickRectangleShapePrivate that
  Python can read are attributes, 42 in all: 'shapePath', 'topPathLine',
  'topPathMove', 'topRightPathArc', 'rightPathLine', 'rightPathMove',
  'bottomRightPathArc', 'bottomPathLine', 'bottomPathMove',
  'bottomLeftPathArc', 'leftPathLine', 'topLeftPathArc', 'radius',
  'topLeftRadius', 'topRightRadius', 'bottomLeftRadius', 'bottomRightRadius',
  'effectiveTopLeftRadius', 'effectiveTopRightRadius',
  'effectiveBottomLeftRadius', 'effectiveBottomRightRadius',
  'explicitTopLeftRadius', 'explicitTopRightRadius',
  'explicitBottomLeftRadius', 'explicitBottomRightRadius', 'drawTop',
  'drawRight', 'drawBottom', 'drawLeft', 'bevel', 'topLeftBevel',
  'topRightBevel', 'bottomLeftBevel', 'bottomRightBevel',
  'explicitTopLeftBevel', 'explicitTopRightBevel', 'explicitBottomLeftBevel',
  'explicitBottomRightBevel', 'borderOffset', 'borderRadiusAdjustment',
  'firstVisibleEdge', 'borderMode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickRectangleShape *QQuickRectangleShapePrivate::q_func()
    const': takes in Python what 'QQuickRectangleShape
    *QQuickRectangleShapePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickRectangleShapePrivate is created at the first use, not by
    'QQuickRectangleShapePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickRectangleShapePrivate.
  """

  #  The enums Qt writes inside QQuickRectangleShapePrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Edge(CuteNum, scoped=True):
    """
    The enum 'QQuickRectangleShapePrivate::Edge' of Qt, with the 5 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Top = Kee[int](0)
    Right = Kee[int](1)
    Bottom = Kee[int](2)
    Left = Kee[int](3)
    NEdges = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickRectangleShape)
  @overload(NoneType)
  def get(
      p: Optional[QQuickRectangleShape],
  ) -> Optional[QQuickRectangleShapePrivate]:
    """
    Calls Qt's 'QQuickRectangleShapePrivate
    *QQuickRectangleShapePrivate::get(QQuickRectangleShape *p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleshapeprivate.html#get

    Parameters
    ----------

    p : Optional[QQuickRectangleShape]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickRectangleShapePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickRectangleShapePrivate
    #      *QQuickRectangleShapePrivate::get(QQuickRectangleShape *p)
    address = Rituals.callFrom(
        'QtQuickShapesDesignHelpers',
        'ritual_ZN27QQuickRectangleShapePrivate3getEP20QQuickRectangleShape',
        CuteMixin._addressOf(p),
    )
    return QQuickRectangleShapePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickRectangleShapePrivate'

  #  A C++ QQuickRectangleShapePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickRectangleShapePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickRectangleShapePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  shapePath = Field()
  topPathLine = Field()
  topPathMove = Field()
  topRightPathArc = Field()
  rightPathLine = Field()
  rightPathMove = Field()
  bottomRightPathArc = Field()
  bottomPathLine = Field()
  bottomPathMove = Field()
  bottomLeftPathArc = Field()
  leftPathLine = Field()
  topLeftPathArc = Field()
  radius = Field()
  topLeftRadius = Field()
  topRightRadius = Field()
  bottomLeftRadius = Field()
  bottomRightRadius = Field()
  effectiveTopLeftRadius = Field()
  effectiveTopRightRadius = Field()
  effectiveBottomLeftRadius = Field()
  effectiveBottomRightRadius = Field()
  explicitTopLeftRadius = Field()
  explicitTopRightRadius = Field()
  explicitBottomLeftRadius = Field()
  explicitBottomRightRadius = Field()
  drawTop = Field()
  drawRight = Field()
  drawBottom = Field()
  drawLeft = Field()
  bevel = Field()
  topLeftBevel = Field()
  topRightBevel = Field()
  bottomLeftBevel = Field()
  bottomRightBevel = Field()
  explicitTopLeftBevel = Field()
  explicitTopRightBevel = Field()
  explicitBottomLeftBevel = Field()
  explicitBottomRightBevel = Field()
  borderOffset = Field()
  borderRadiusAdjustment = Field()
  firstVisibleEdge = Field()
  borderMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shapePath.GET
  def _getShapePath(self) -> Optional[QQuickShapePath]:
    """
    Reads Qt's data member 'QQuickShapePath *
    QQuickRectangleShapePrivate::shapePath'.
    """
    #  reads the data member QQuickShapePath *
    #      QQuickRectangleShapePrivate::shapePath
    address = self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate9shapePath',
    )
    from ..QtQuickShapes import QQuickShapePath
    return QQuickShapePath._cuteAt(address)

  @topPathLine.GET
  def _getTopPathLine(self) -> Optional[QQuickPathLine]:
    """
    Reads Qt's data member 'QQuickPathLine *
    QQuickRectangleShapePrivate::topPathLine'.
    """
    #  reads the data member QQuickPathLine *
    #      QQuickRectangleShapePrivate::topPathLine
    address = self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate11topPathLine',
    )
    from ..QtQuick import QQuickPathLine
    return QQuickPathLine._cuteAt(address)

  @topPathMove.GET
  def _getTopPathMove(self) -> Optional[QQuickPathMove]:
    """
    Reads Qt's data member 'QQuickPathMove *
    QQuickRectangleShapePrivate::topPathMove'.
    """
    #  reads the data member QQuickPathMove *
    #      QQuickRectangleShapePrivate::topPathMove
    address = self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate11topPathMove',
    )
    from ..QtQuick import QQuickPathMove
    return QQuickPathMove._cuteAt(address)

  @topRightPathArc.GET
  def _getTopRightPathArc(self) -> Optional[QQuickPathArc]:
    """
    Reads Qt's data member 'QQuickPathArc *
    QQuickRectangleShapePrivate::topRightPathArc'.
    """
    #  reads the data member QQuickPathArc *
    #      QQuickRectangleShapePrivate::topRightPathArc
    address = self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate15topRightPathArc',
    )
    from ..QtQuick import QQuickPathArc
    return QQuickPathArc._cuteAt(address)

  @rightPathLine.GET
  def _getRightPathLine(self) -> Optional[QQuickPathLine]:
    """
    Reads Qt's data member 'QQuickPathLine *
    QQuickRectangleShapePrivate::rightPathLine'.
    """
    #  reads the data member QQuickPathLine *
    #      QQuickRectangleShapePrivate::rightPathLine
    address = self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate13rightPathLine',
    )
    from ..QtQuick import QQuickPathLine
    return QQuickPathLine._cuteAt(address)

  @rightPathMove.GET
  def _getRightPathMove(self) -> Optional[QQuickPathMove]:
    """
    Reads Qt's data member 'QQuickPathMove *
    QQuickRectangleShapePrivate::rightPathMove'.
    """
    #  reads the data member QQuickPathMove *
    #      QQuickRectangleShapePrivate::rightPathMove
    address = self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate13rightPathMove',
    )
    from ..QtQuick import QQuickPathMove
    return QQuickPathMove._cuteAt(address)

  @bottomRightPathArc.GET
  def _getBottomRightPathArc(self) -> Optional[QQuickPathArc]:
    """
    Reads Qt's data member 'QQuickPathArc *
    QQuickRectangleShapePrivate::bottomRightPathArc'.
    """
    #  reads the data member QQuickPathArc *
    #      QQuickRectangleShapePrivate::bottomRightPathArc
    address = self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate18bottomRightPathArc',
    )
    from ..QtQuick import QQuickPathArc
    return QQuickPathArc._cuteAt(address)

  @bottomPathLine.GET
  def _getBottomPathLine(self) -> Optional[QQuickPathLine]:
    """
    Reads Qt's data member 'QQuickPathLine *
    QQuickRectangleShapePrivate::bottomPathLine'.
    """
    #  reads the data member QQuickPathLine *
    #      QQuickRectangleShapePrivate::bottomPathLine
    address = self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate14bottomPathLine',
    )
    from ..QtQuick import QQuickPathLine
    return QQuickPathLine._cuteAt(address)

  @bottomPathMove.GET
  def _getBottomPathMove(self) -> Optional[QQuickPathMove]:
    """
    Reads Qt's data member 'QQuickPathMove *
    QQuickRectangleShapePrivate::bottomPathMove'.
    """
    #  reads the data member QQuickPathMove *
    #      QQuickRectangleShapePrivate::bottomPathMove
    address = self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate14bottomPathMove',
    )
    from ..QtQuick import QQuickPathMove
    return QQuickPathMove._cuteAt(address)

  @bottomLeftPathArc.GET
  def _getBottomLeftPathArc(self) -> Optional[QQuickPathArc]:
    """
    Reads Qt's data member 'QQuickPathArc *
    QQuickRectangleShapePrivate::bottomLeftPathArc'.
    """
    #  reads the data member QQuickPathArc *
    #      QQuickRectangleShapePrivate::bottomLeftPathArc
    address = self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate17bottomLeftPathArc',
    )
    from ..QtQuick import QQuickPathArc
    return QQuickPathArc._cuteAt(address)

  @leftPathLine.GET
  def _getLeftPathLine(self) -> Optional[QQuickPathLine]:
    """
    Reads Qt's data member 'QQuickPathLine *
    QQuickRectangleShapePrivate::leftPathLine'.
    """
    #  reads the data member QQuickPathLine *
    #      QQuickRectangleShapePrivate::leftPathLine
    address = self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate12leftPathLine',
    )
    from ..QtQuick import QQuickPathLine
    return QQuickPathLine._cuteAt(address)

  @topLeftPathArc.GET
  def _getTopLeftPathArc(self) -> Optional[QQuickPathArc]:
    """
    Reads Qt's data member 'QQuickPathArc *
    QQuickRectangleShapePrivate::topLeftPathArc'.
    """
    #  reads the data member QQuickPathArc *
    #      QQuickRectangleShapePrivate::topLeftPathArc
    address = self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate14topLeftPathArc',
    )
    from ..QtQuick import QQuickPathArc
    return QQuickPathArc._cuteAt(address)

  @radius.GET
  def _getRadius(self) -> int:
    """
    Reads Qt's data member 'int QQuickRectangleShapePrivate::radius'.
    """
    #  reads the data member int QQuickRectangleShapePrivate::radius
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate6radius',
    )

  @topLeftRadius.GET
  def _getTopLeftRadius(self) -> int:
    """
    Reads Qt's data member 'int QQuickRectangleShapePrivate::topLeftRadius'.
    """
    #  reads the data member int QQuickRectangleShapePrivate::topLeftRadius
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate13topLeftRadius',
    )

  @topRightRadius.GET
  def _getTopRightRadius(self) -> int:
    """
    Reads Qt's data member 'int QQuickRectangleShapePrivate::topRightRadius'.
    """
    #  reads the data member int QQuickRectangleShapePrivate::topRightRadius
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate14topRightRadius',
    )

  @bottomLeftRadius.GET
  def _getBottomLeftRadius(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickRectangleShapePrivate::bottomLeftRadius'.
    """
    #  reads the data member int
    #      QQuickRectangleShapePrivate::bottomLeftRadius
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate16bottomLeftRadius',
    )

  @bottomRightRadius.GET
  def _getBottomRightRadius(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickRectangleShapePrivate::bottomRightRadius'.
    """
    #  reads the data member int
    #      QQuickRectangleShapePrivate::bottomRightRadius
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate17bottomRightRadius',
    )

  @effectiveTopLeftRadius.GET
  def _getEffectiveTopLeftRadius(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickRectangleShapePrivate::effectiveTopLeftRadius'.
    """
    #  reads the data member int
    #      QQuickRectangleShapePrivate::effectiveTopLeftRadius
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate22effectiveTopLeftRadius',
    )

  @effectiveTopRightRadius.GET
  def _getEffectiveTopRightRadius(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickRectangleShapePrivate::effectiveTopRightRadius'.
    """
    #  reads the data member int
    #      QQuickRectangleShapePrivate::effectiveTopRightRadius
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate23effectiveTopRightRadius',
    )

  @effectiveBottomLeftRadius.GET
  def _getEffectiveBottomLeftRadius(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickRectangleShapePrivate::effectiveBottomLeftRadius'.
    """
    #  reads the data member int
    #      QQuickRectangleShapePrivate::effectiveBottomLeftRadius
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate25effectiveBottomLeftRadiu'
        's',
    )

  @effectiveBottomRightRadius.GET
  def _getEffectiveBottomRightRadius(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickRectangleShapePrivate::effectiveBottomRightRadius'.
    """
    #  reads the data member int
    #      QQuickRectangleShapePrivate::effectiveBottomRightRadius
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate26effectiveBottomRightRadi'
        'us',
    )

  @explicitTopLeftRadius.GET
  def _getExplicitTopLeftRadius(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitTopLeftRadius'.
    """
    #  reads the data member bool
    #      QQuickRectangleShapePrivate::explicitTopLeftRadius
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate21explicitTopLeftRadius',
    )

  @explicitTopRightRadius.GET
  def _getExplicitTopRightRadius(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitTopRightRadius'.
    """
    #  reads the data member bool
    #      QQuickRectangleShapePrivate::explicitTopRightRadius
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate22explicitTopRightRadius',
    )

  @explicitBottomLeftRadius.GET
  def _getExplicitBottomLeftRadius(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitBottomLeftRadius'.
    """
    #  reads the data member bool
    #      QQuickRectangleShapePrivate::explicitBottomLeftRadius
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate24explicitBottomLeftRadius',
    )

  @explicitBottomRightRadius.GET
  def _getExplicitBottomRightRadius(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitBottomRightRadius'.
    """
    #  reads the data member bool
    #      QQuickRectangleShapePrivate::explicitBottomRightRadius
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate25explicitBottomRightRadiu'
        's',
    )

  @drawTop.GET
  def _getDrawTop(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickRectangleShapePrivate::drawTop'.
    """
    #  reads the data member bool QQuickRectangleShapePrivate::drawTop
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate7drawTop',
    )

  @drawRight.GET
  def _getDrawRight(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickRectangleShapePrivate::drawRight'.
    """
    #  reads the data member bool QQuickRectangleShapePrivate::drawRight
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate9drawRight',
    )

  @drawBottom.GET
  def _getDrawBottom(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickRectangleShapePrivate::drawBottom'.
    """
    #  reads the data member bool QQuickRectangleShapePrivate::drawBottom
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate10drawBottom',
    )

  @drawLeft.GET
  def _getDrawLeft(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickRectangleShapePrivate::drawLeft'.
    """
    #  reads the data member bool QQuickRectangleShapePrivate::drawLeft
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate8drawLeft',
    )

  @bevel.GET
  def _getBevel(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickRectangleShapePrivate::bevel'.
    """
    #  reads the data member bool QQuickRectangleShapePrivate::bevel
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate5bevel',
    )

  @topLeftBevel.GET
  def _getTopLeftBevel(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickRectangleShapePrivate::topLeftBevel'.
    """
    #  reads the data member bool QQuickRectangleShapePrivate::topLeftBevel
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate12topLeftBevel',
    )

  @topRightBevel.GET
  def _getTopRightBevel(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickRectangleShapePrivate::topRightBevel'.
    """
    #  reads the data member bool QQuickRectangleShapePrivate::topRightBevel
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate13topRightBevel',
    )

  @bottomLeftBevel.GET
  def _getBottomLeftBevel(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickRectangleShapePrivate::bottomLeftBevel'.
    """
    #  reads the data member bool
    #      QQuickRectangleShapePrivate::bottomLeftBevel
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate15bottomLeftBevel',
    )

  @bottomRightBevel.GET
  def _getBottomRightBevel(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickRectangleShapePrivate::bottomRightBevel'.
    """
    #  reads the data member bool
    #      QQuickRectangleShapePrivate::bottomRightBevel
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate16bottomRightBevel',
    )

  @explicitTopLeftBevel.GET
  def _getExplicitTopLeftBevel(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitTopLeftBevel'.
    """
    #  reads the data member bool
    #      QQuickRectangleShapePrivate::explicitTopLeftBevel
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate20explicitTopLeftBevel',
    )

  @explicitTopRightBevel.GET
  def _getExplicitTopRightBevel(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitTopRightBevel'.
    """
    #  reads the data member bool
    #      QQuickRectangleShapePrivate::explicitTopRightBevel
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate21explicitTopRightBevel',
    )

  @explicitBottomLeftBevel.GET
  def _getExplicitBottomLeftBevel(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitBottomLeftBevel'.
    """
    #  reads the data member bool
    #      QQuickRectangleShapePrivate::explicitBottomLeftBevel
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate23explicitBottomLeftBevel',
    )

  @explicitBottomRightBevel.GET
  def _getExplicitBottomRightBevel(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitBottomRightBevel'.
    """
    #  reads the data member bool
    #      QQuickRectangleShapePrivate::explicitBottomRightBevel
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate24explicitBottomRightBevel',
    )

  @borderOffset.GET
  def _getBorderOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickRectangleShapePrivate::borderOffset'.
    """
    #  reads the data member qreal QQuickRectangleShapePrivate::borderOffset
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate12borderOffset',
    )

  @borderRadiusAdjustment.GET
  def _getBorderRadiusAdjustment(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickRectangleShapePrivate::borderRadiusAdjustment'.
    """
    #  reads the data member qreal
    #      QQuickRectangleShapePrivate::borderRadiusAdjustment
    return self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate22borderRadiusAdjustment',
    )

  @firstVisibleEdge.GET
  def _getFirstVisibleEdge(self) -> Edge:
    """
    Reads Qt's data member 'QQuickRectangleShapePrivate::Edge
    QQuickRectangleShapePrivate::firstVisibleEdge'.
    """
    #  reads the data member Edge
    #      QQuickRectangleShapePrivate::firstVisibleEdge
    return QQuickRectangleShapePrivate.Edge(self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate16firstVisibleEdge',
    ))

  @borderMode.GET
  def _getBorderMode(self) -> QQuickRectangleShape.BorderMode:
    """
    Reads Qt's data member 'QQuickRectangleShape::BorderMode
    QQuickRectangleShapePrivate::borderMode'.
    """
    #  reads the data member QQuickRectangleShape::BorderMode
    #      QQuickRectangleShapePrivate::borderMode
    return QQuickRectangleShape.BorderMode(self.uglySide.call(
        'ritual_get_27QQuickRectangleShapePrivate10borderMode',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shapePath.SET
  def _setShapePath(self, value: QQuickShapePath) -> None:
    """
    Writes Qt's data member 'QQuickShapePath *
    QQuickRectangleShapePrivate::shapePath'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuickShapes import QQuickShapePath
    if not isinstance(value, (QQuickShapePath, NoneType)):
      raise TypeException('shapePath', value, QQuickShapePath, NoneType)
    #  writes the data member QQuickShapePath *
    #      QQuickRectangleShapePrivate::shapePath
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate9shapePath',
        self._addressOf(value),
    )

  @topPathLine.SET
  def _setTopPathLine(self, value: QQuickPathLine) -> None:
    """
    Writes Qt's data member 'QQuickPathLine *
    QQuickRectangleShapePrivate::topPathLine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickPathLine
    if not isinstance(value, (QQuickPathLine, NoneType)):
      raise TypeException('topPathLine', value, QQuickPathLine, NoneType)
    #  writes the data member QQuickPathLine *
    #      QQuickRectangleShapePrivate::topPathLine
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate11topPathLine',
        self._addressOf(value),
    )

  @topPathMove.SET
  def _setTopPathMove(self, value: QQuickPathMove) -> None:
    """
    Writes Qt's data member 'QQuickPathMove *
    QQuickRectangleShapePrivate::topPathMove'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickPathMove
    if not isinstance(value, (QQuickPathMove, NoneType)):
      raise TypeException('topPathMove', value, QQuickPathMove, NoneType)
    #  writes the data member QQuickPathMove *
    #      QQuickRectangleShapePrivate::topPathMove
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate11topPathMove',
        self._addressOf(value),
    )

  @topRightPathArc.SET
  def _setTopRightPathArc(self, value: QQuickPathArc) -> None:
    """
    Writes Qt's data member 'QQuickPathArc *
    QQuickRectangleShapePrivate::topRightPathArc'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickPathArc
    if not isinstance(value, (QQuickPathArc, NoneType)):
      raise TypeException('topRightPathArc', value, QQuickPathArc, NoneType)
    #  writes the data member QQuickPathArc *
    #      QQuickRectangleShapePrivate::topRightPathArc
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate15topRightPathArc',
        self._addressOf(value),
    )

  @rightPathLine.SET
  def _setRightPathLine(self, value: QQuickPathLine) -> None:
    """
    Writes Qt's data member 'QQuickPathLine *
    QQuickRectangleShapePrivate::rightPathLine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickPathLine
    if not isinstance(value, (QQuickPathLine, NoneType)):
      raise TypeException('rightPathLine', value, QQuickPathLine, NoneType)
    #  writes the data member QQuickPathLine *
    #      QQuickRectangleShapePrivate::rightPathLine
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate13rightPathLine',
        self._addressOf(value),
    )

  @rightPathMove.SET
  def _setRightPathMove(self, value: QQuickPathMove) -> None:
    """
    Writes Qt's data member 'QQuickPathMove *
    QQuickRectangleShapePrivate::rightPathMove'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickPathMove
    if not isinstance(value, (QQuickPathMove, NoneType)):
      raise TypeException('rightPathMove', value, QQuickPathMove, NoneType)
    #  writes the data member QQuickPathMove *
    #      QQuickRectangleShapePrivate::rightPathMove
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate13rightPathMove',
        self._addressOf(value),
    )

  @bottomRightPathArc.SET
  def _setBottomRightPathArc(self, value: QQuickPathArc) -> None:
    """
    Writes Qt's data member 'QQuickPathArc *
    QQuickRectangleShapePrivate::bottomRightPathArc'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickPathArc
    if not isinstance(value, (QQuickPathArc, NoneType)):
      raise TypeException(
          'bottomRightPathArc', value, QQuickPathArc, NoneType)
    #  writes the data member QQuickPathArc *
    #      QQuickRectangleShapePrivate::bottomRightPathArc
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate18bottomRightPathArc',
        self._addressOf(value),
    )

  @bottomPathLine.SET
  def _setBottomPathLine(self, value: QQuickPathLine) -> None:
    """
    Writes Qt's data member 'QQuickPathLine *
    QQuickRectangleShapePrivate::bottomPathLine'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickPathLine
    if not isinstance(value, (QQuickPathLine, NoneType)):
      raise TypeException('bottomPathLine', value, QQuickPathLine, NoneType)
    #  writes the data member QQuickPathLine *
    #      QQuickRectangleShapePrivate::bottomPathLine
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate14bottomPathLine',
        self._addressOf(value),
    )

  @bottomPathMove.SET
  def _setBottomPathMove(self, value: QQuickPathMove) -> None:
    """
    Writes Qt's data member 'QQuickPathMove *
    QQuickRectangleShapePrivate::bottomPathMove'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickPathMove
    if not isinstance(value, (QQuickPathMove, NoneType)):
      raise TypeException('bottomPathMove', value, QQuickPathMove, NoneType)
    #  writes the data member QQuickPathMove *
    #      QQuickRectangleShapePrivate::bottomPathMove
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate14bottomPathMove',
        self._addressOf(value),
    )

  @bottomLeftPathArc.SET
  def _setBottomLeftPathArc(self, value: QQuickPathArc) -> None:
    """
    Writes Qt's data member 'QQuickPathArc *
    QQuickRectangleShapePrivate::bottomLeftPathArc'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickPathArc
    if not isinstance(value, (QQuickPathArc, NoneType)):
      raise TypeException(
          'bottomLeftPathArc', value, QQuickPathArc, NoneType)
    #  writes the data member QQuickPathArc *
    #      QQuickRectangleShapePrivate::bottomLeftPathArc
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate17bottomLeftPathArc',
        self._addressOf(value),
    )

  @leftPathLine.SET
  def _setLeftPathLine(self, value: QQuickPathLine) -> None:
    """
    Writes Qt's data member 'QQuickPathLine *
    QQuickRectangleShapePrivate::leftPathLine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickPathLine
    if not isinstance(value, (QQuickPathLine, NoneType)):
      raise TypeException('leftPathLine', value, QQuickPathLine, NoneType)
    #  writes the data member QQuickPathLine *
    #      QQuickRectangleShapePrivate::leftPathLine
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate12leftPathLine',
        self._addressOf(value),
    )

  @topLeftPathArc.SET
  def _setTopLeftPathArc(self, value: QQuickPathArc) -> None:
    """
    Writes Qt's data member 'QQuickPathArc *
    QQuickRectangleShapePrivate::topLeftPathArc'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickPathArc
    if not isinstance(value, (QQuickPathArc, NoneType)):
      raise TypeException('topLeftPathArc', value, QQuickPathArc, NoneType)
    #  writes the data member QQuickPathArc *
    #      QQuickRectangleShapePrivate::topLeftPathArc
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate14topLeftPathArc',
        self._addressOf(value),
    )

  @radius.SET
  def _setRadius(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickRectangleShapePrivate::radius'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('radius', value, int)
    #  writes the data member int QQuickRectangleShapePrivate::radius
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate6radius', value,
    )

  @topLeftRadius.SET
  def _setTopLeftRadius(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickRectangleShapePrivate::topLeftRadius'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('topLeftRadius', value, int)
    #  writes the data member int QQuickRectangleShapePrivate::topLeftRadius
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate13topLeftRadius', value,
    )

  @topRightRadius.SET
  def _setTopRightRadius(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickRectangleShapePrivate::topRightRadius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('topRightRadius', value, int)
    #  writes the data member int QQuickRectangleShapePrivate::topRightRadius
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate14topRightRadius', value,
    )

  @bottomLeftRadius.SET
  def _setBottomLeftRadius(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickRectangleShapePrivate::bottomLeftRadius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bottomLeftRadius', value, int)
    #  writes the data member int
    #      QQuickRectangleShapePrivate::bottomLeftRadius
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate16bottomLeftRadius', value,
    )

  @bottomRightRadius.SET
  def _setBottomRightRadius(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickRectangleShapePrivate::bottomRightRadius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bottomRightRadius', value, int)
    #  writes the data member int
    #      QQuickRectangleShapePrivate::bottomRightRadius
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate17bottomRightRadius', value,
    )

  @effectiveTopLeftRadius.SET
  def _setEffectiveTopLeftRadius(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickRectangleShapePrivate::effectiveTopLeftRadius'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('effectiveTopLeftRadius', value, int)
    #  writes the data member int
    #      QQuickRectangleShapePrivate::effectiveTopLeftRadius
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate22effectiveTopLeftRadius',
        value,
    )

  @effectiveTopRightRadius.SET
  def _setEffectiveTopRightRadius(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickRectangleShapePrivate::effectiveTopRightRadius'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('effectiveTopRightRadius', value, int)
    #  writes the data member int
    #      QQuickRectangleShapePrivate::effectiveTopRightRadius
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate23effectiveTopRightRadius',
        value,
    )

  @effectiveBottomLeftRadius.SET
  def _setEffectiveBottomLeftRadius(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickRectangleShapePrivate::effectiveBottomLeftRadius'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('effectiveBottomLeftRadius', value, int)
    #  writes the data member int
    #      QQuickRectangleShapePrivate::effectiveBottomLeftRadius
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate25effectiveBottomLeftRadiu'
        's',
        value,
    )

  @effectiveBottomRightRadius.SET
  def _setEffectiveBottomRightRadius(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickRectangleShapePrivate::effectiveBottomRightRadius'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('effectiveBottomRightRadius', value, int)
    #  writes the data member int
    #      QQuickRectangleShapePrivate::effectiveBottomRightRadius
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate26effectiveBottomRightRadi'
        'us',
        value,
    )

  @explicitTopLeftRadius.SET
  def _setExplicitTopLeftRadius(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitTopLeftRadius'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitTopLeftRadius', value, bool)
    #  writes the data member bool
    #      QQuickRectangleShapePrivate::explicitTopLeftRadius
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate21explicitTopLeftRadius',
        value,
    )

  @explicitTopRightRadius.SET
  def _setExplicitTopRightRadius(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitTopRightRadius'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitTopRightRadius', value, bool)
    #  writes the data member bool
    #      QQuickRectangleShapePrivate::explicitTopRightRadius
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate22explicitTopRightRadius',
        value,
    )

  @explicitBottomLeftRadius.SET
  def _setExplicitBottomLeftRadius(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitBottomLeftRadius'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitBottomLeftRadius', value, bool)
    #  writes the data member bool
    #      QQuickRectangleShapePrivate::explicitBottomLeftRadius
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate24explicitBottomLeftRadius',
        value,
    )

  @explicitBottomRightRadius.SET
  def _setExplicitBottomRightRadius(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitBottomRightRadius'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitBottomRightRadius', value, bool)
    #  writes the data member bool
    #      QQuickRectangleShapePrivate::explicitBottomRightRadius
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate25explicitBottomRightRadiu'
        's',
        value,
    )

  @drawTop.SET
  def _setDrawTop(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickRectangleShapePrivate::drawTop'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('drawTop', value, bool)
    #  writes the data member bool QQuickRectangleShapePrivate::drawTop
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate7drawTop', value,
    )

  @drawRight.SET
  def _setDrawRight(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickRectangleShapePrivate::drawRight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('drawRight', value, bool)
    #  writes the data member bool QQuickRectangleShapePrivate::drawRight
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate9drawRight', value,
    )

  @drawBottom.SET
  def _setDrawBottom(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickRectangleShapePrivate::drawBottom'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('drawBottom', value, bool)
    #  writes the data member bool QQuickRectangleShapePrivate::drawBottom
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate10drawBottom', value,
    )

  @drawLeft.SET
  def _setDrawLeft(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickRectangleShapePrivate::drawLeft'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('drawLeft', value, bool)
    #  writes the data member bool QQuickRectangleShapePrivate::drawLeft
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate8drawLeft', value,
    )

  @bevel.SET
  def _setBevel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickRectangleShapePrivate::bevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('bevel', value, bool)
    #  writes the data member bool QQuickRectangleShapePrivate::bevel
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate5bevel', value,
    )

  @topLeftBevel.SET
  def _setTopLeftBevel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickRectangleShapePrivate::topLeftBevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('topLeftBevel', value, bool)
    #  writes the data member bool QQuickRectangleShapePrivate::topLeftBevel
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate12topLeftBevel', value,
    )

  @topRightBevel.SET
  def _setTopRightBevel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickRectangleShapePrivate::topRightBevel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('topRightBevel', value, bool)
    #  writes the data member bool QQuickRectangleShapePrivate::topRightBevel
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate13topRightBevel', value,
    )

  @bottomLeftBevel.SET
  def _setBottomLeftBevel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickRectangleShapePrivate::bottomLeftBevel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('bottomLeftBevel', value, bool)
    #  writes the data member bool
    #      QQuickRectangleShapePrivate::bottomLeftBevel
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate15bottomLeftBevel', value,
    )

  @bottomRightBevel.SET
  def _setBottomRightBevel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickRectangleShapePrivate::bottomRightBevel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('bottomRightBevel', value, bool)
    #  writes the data member bool
    #      QQuickRectangleShapePrivate::bottomRightBevel
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate16bottomRightBevel', value,
    )

  @explicitTopLeftBevel.SET
  def _setExplicitTopLeftBevel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitTopLeftBevel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitTopLeftBevel', value, bool)
    #  writes the data member bool
    #      QQuickRectangleShapePrivate::explicitTopLeftBevel
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate20explicitTopLeftBevel',
        value,
    )

  @explicitTopRightBevel.SET
  def _setExplicitTopRightBevel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitTopRightBevel'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitTopRightBevel', value, bool)
    #  writes the data member bool
    #      QQuickRectangleShapePrivate::explicitTopRightBevel
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate21explicitTopRightBevel',
        value,
    )

  @explicitBottomLeftBevel.SET
  def _setExplicitBottomLeftBevel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitBottomLeftBevel'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitBottomLeftBevel', value, bool)
    #  writes the data member bool
    #      QQuickRectangleShapePrivate::explicitBottomLeftBevel
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate23explicitBottomLeftBevel',
        value,
    )

  @explicitBottomRightBevel.SET
  def _setExplicitBottomRightBevel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickRectangleShapePrivate::explicitBottomRightBevel'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitBottomRightBevel', value, bool)
    #  writes the data member bool
    #      QQuickRectangleShapePrivate::explicitBottomRightBevel
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate24explicitBottomRightBevel',
        value,
    )

  @borderOffset.SET
  def _setBorderOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickRectangleShapePrivate::borderOffset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('borderOffset', value, int, float)
    #  writes the data member qreal QQuickRectangleShapePrivate::borderOffset
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate12borderOffset', value,
    )

  @borderRadiusAdjustment.SET
  def _setBorderRadiusAdjustment(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickRectangleShapePrivate::borderRadiusAdjustment'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('borderRadiusAdjustment', value, int, float)
    #  writes the data member qreal
    #      QQuickRectangleShapePrivate::borderRadiusAdjustment
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate22borderRadiusAdjustment',
        value,
    )

  @firstVisibleEdge.SET
  def _setFirstVisibleEdge(self, value: Edge) -> None:
    """
    Writes Qt's data member 'QQuickRectangleShapePrivate::Edge
    QQuickRectangleShapePrivate::firstVisibleEdge'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickRectangleShapePrivate.Edge):
      raise TypeException(
          'firstVisibleEdge', value, QQuickRectangleShapePrivate.Edge)
    #  writes the data member Edge
    #      QQuickRectangleShapePrivate::firstVisibleEdge
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate16firstVisibleEdge',
        value.value,
    )

  @borderMode.SET
  def _setBorderMode(self, value: QQuickRectangleShape.BorderMode) -> None:
    """
    Writes Qt's data member 'QQuickRectangleShape::BorderMode
    QQuickRectangleShapePrivate::borderMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickRectangleShape.BorderMode):
      raise TypeException(
          'borderMode', value, QQuickRectangleShape.BorderMode)
    #  writes the data member QQuickRectangleShape::BorderMode
    #      QQuickRectangleShapePrivate::borderMode
    self.uglySide.call(
        'ritual_set_27QQuickRectangleShapePrivate10borderMode', value.value,
    )

  @overload(int, QQml.PropertyUtils.State)
  def setTopLeftRadius(
      self,
      topLeftRadius: int,
      propertyState: QQml.PropertyUtils.State,
  ) -> None:
    """
    Calls Qt's 'void QQuickRectangleShapePrivate::setTopLeftRadius(int
    topLeftRadius, QQml::PropertyUtils::State propertyState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleshapeprivate.html#setTopLeftRadius

    Parameters
    ----------

    topLeftRadius : int
      Passed on as it is.

    propertyState : QQml.PropertyUtils.State
      Passed on as its number.
    """
    #  void QQuickRectangleShapePrivate::setTopLeftRadius(int topLeftRadius,
    #      QQml::PropertyUtils::State propertyState)
    self.uglySide.call(
        'ritual_ZN27QQuickRectangleShapePrivate16setTopLeftRadiusEiN4QQml13'
        'PropertyUtils5StateE',
        topLeftRadius, propertyState.value,
    )

  @overload(int, QQml.PropertyUtils.State)
  def setTopRightRadius(
      self,
      topRightRadius: int,
      propertyState: QQml.PropertyUtils.State,
  ) -> None:
    """
    Calls Qt's 'void QQuickRectangleShapePrivate::setTopRightRadius(int
    topRightRadius, QQml::PropertyUtils::State propertyState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleshapeprivate.html#setTopRightRadius

    Parameters
    ----------

    topRightRadius : int
      Passed on as it is.

    propertyState : QQml.PropertyUtils.State
      Passed on as its number.
    """
    #  void QQuickRectangleShapePrivate::setTopRightRadius(int
    #      topRightRadius, QQml::PropertyUtils::State propertyState)
    self.uglySide.call(
        'ritual_ZN27QQuickRectangleShapePrivate17setTopRightRadiusEiN4QQml1'
        '3PropertyUtils5StateE',
        topRightRadius, propertyState.value,
    )

  @overload(int, QQml.PropertyUtils.State)
  def setBottomLeftRadius(
      self,
      bottomLeftRadius: int,
      propertyState: QQml.PropertyUtils.State,
  ) -> None:
    """
    Calls Qt's 'void QQuickRectangleShapePrivate::setBottomLeftRadius(int
    bottomLeftRadius, QQml::PropertyUtils::State propertyState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleshapeprivate.html

    Parameters
    ----------

    bottomLeftRadius : int
      Passed on as it is.

    propertyState : QQml.PropertyUtils.State
      Passed on as its number.
    """
    #  void QQuickRectangleShapePrivate::setBottomLeftRadius(int
    #      bottomLeftRadius, QQml::PropertyUtils::State propertyState)
    self.uglySide.call(
        'ritual_ZN27QQuickRectangleShapePrivate19setBottomLeftRadiusEiN4QQm'
        'l13PropertyUtils5StateE',
        bottomLeftRadius, propertyState.value,
    )

  @overload(int, QQml.PropertyUtils.State)
  def setBottomRightRadius(
      self,
      bottomRightRadius: int,
      propertyState: QQml.PropertyUtils.State,
  ) -> None:
    """
    Calls Qt's 'void QQuickRectangleShapePrivate::setBottomRightRadius(int
    bottomRightRadius, QQml::PropertyUtils::State propertyState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleshapeprivate.html

    Parameters
    ----------

    bottomRightRadius : int
      Passed on as it is.

    propertyState : QQml.PropertyUtils.State
      Passed on as its number.
    """
    #  void QQuickRectangleShapePrivate::setBottomRightRadius(int
    #      bottomRightRadius, QQml::PropertyUtils::State propertyState)
    self.uglySide.call(
        'ritual_ZN27QQuickRectangleShapePrivate20setBottomRightRadiusEiN4QQ'
        'ml13PropertyUtils5StateE',
        bottomRightRadius, propertyState.value,
    )

  @overload(bool, QQml.PropertyUtils.State)
  def setTopLeftBevel(
      self,
      topLeftBevel: bool,
      propertyState: QQml.PropertyUtils.State,
  ) -> None:
    """
    Calls Qt's 'void QQuickRectangleShapePrivate::setTopLeftBevel(bool
    topLeftBevel, QQml::PropertyUtils::State propertyState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleshapeprivate.html#setTopLeftBevel

    Parameters
    ----------

    topLeftBevel : bool
      Passed on as it is.

    propertyState : QQml.PropertyUtils.State
      Passed on as its number.
    """
    #  void QQuickRectangleShapePrivate::setTopLeftBevel(bool topLeftBevel,
    #      QQml::PropertyUtils::State propertyState)
    self.uglySide.call(
        'ritual_ZN27QQuickRectangleShapePrivate15setTopLeftBevelEbN4QQml13P'
        'ropertyUtils5StateE',
        topLeftBevel, propertyState.value,
    )

  @overload(bool, QQml.PropertyUtils.State)
  def setTopRightBevel(
      self,
      topRightBevel: bool,
      propertyState: QQml.PropertyUtils.State,
  ) -> None:
    """
    Calls Qt's 'void QQuickRectangleShapePrivate::setTopRightBevel(bool
    topRightBevel, QQml::PropertyUtils::State propertyState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleshapeprivate.html#setTopRightBevel

    Parameters
    ----------

    topRightBevel : bool
      Passed on as it is.

    propertyState : QQml.PropertyUtils.State
      Passed on as its number.
    """
    #  void QQuickRectangleShapePrivate::setTopRightBevel(bool topRightBevel,
    #      QQml::PropertyUtils::State propertyState)
    self.uglySide.call(
        'ritual_ZN27QQuickRectangleShapePrivate16setTopRightBevelEbN4QQml13'
        'PropertyUtils5StateE',
        topRightBevel, propertyState.value,
    )

  @overload(bool, QQml.PropertyUtils.State)
  def setBottomLeftBevel(
      self,
      bottomLeftBevel: bool,
      propertyState: QQml.PropertyUtils.State,
  ) -> None:
    """
    Calls Qt's 'void QQuickRectangleShapePrivate::setBottomLeftBevel(bool
    bottomLeftBevel, QQml::PropertyUtils::State propertyState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleshapeprivate.html

    Parameters
    ----------

    bottomLeftBevel : bool
      Passed on as it is.

    propertyState : QQml.PropertyUtils.State
      Passed on as its number.
    """
    #  void QQuickRectangleShapePrivate::setBottomLeftBevel(bool
    #      bottomLeftBevel, QQml::PropertyUtils::State propertyState)
    self.uglySide.call(
        'ritual_ZN27QQuickRectangleShapePrivate18setBottomLeftBevelEbN4QQml'
        '13PropertyUtils5StateE',
        bottomLeftBevel, propertyState.value,
    )

  @overload(bool, QQml.PropertyUtils.State)
  def setBottomRightBevel(
      self,
      bottomRightBevel: bool,
      propertyState: QQml.PropertyUtils.State,
  ) -> None:
    """
    Calls Qt's 'void QQuickRectangleShapePrivate::setBottomRightBevel(bool
    bottomRightBevel, QQml::PropertyUtils::State propertyState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleshapeprivate.html

    Parameters
    ----------

    bottomRightBevel : bool
      Passed on as it is.

    propertyState : QQml.PropertyUtils.State
      Passed on as its number.
    """
    #  void QQuickRectangleShapePrivate::setBottomRightBevel(bool
    #      bottomRightBevel, QQml::PropertyUtils::State propertyState)
    self.uglySide.call(
        'ritual_ZN27QQuickRectangleShapePrivate19setBottomRightBevelEbN4QQm'
        'l13PropertyUtils5StateE',
        bottomRightBevel, propertyState.value,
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickRectangleShapePrivate::QQuickRectangleShapePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleshapeprivate.html
    """
    #  QQuickRectangleShapePrivate::QQuickRectangleShapePrivate()
    self._noteCreation(QQuickRectangleShapePrivate, lambda: Rituals.callFrom(
        'QtQuickShapesDesignHelpers',
        'ritual_ZN27QQuickRectangleShapePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickRectangleShape]:
    """
    Calls Qt's 'QQuickRectangleShape *QQuickRectangleShapePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleshapeprivate.html#q_func

    Returns
    -------

    Optional[QQuickRectangleShape]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickRectangleShape *QQuickRectangleShapePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QQuickRectangleShapePrivate6q_funcEv',
    )
    return QQuickRectangleShape._cuteAt(address)

  def maybeUpdateElements(self) -> None:
    """
    Calls Qt's 'void QQuickRectangleShapePrivate::maybeUpdateElements()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleshapeprivate.html
    """
    #  void QQuickRectangleShapePrivate::maybeUpdateElements()
    self.uglySide.call(
        'ritual_ZN27QQuickRectangleShapePrivate19maybeUpdateElementsEv',
    )

  def calculateIndependentRadii(self) -> None:
    """
    Calls Qt's 'void
    QQuickRectangleShapePrivate::calculateIndependentRadii()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrectangleshapeprivate.html
    """
    #  void QQuickRectangleShapePrivate::calculateIndependentRadii()
    self.uglySide.call(
        'ritual_ZN27QQuickRectangleShapePrivate25calculateIndependentRadiiE'
        'v',
    )
