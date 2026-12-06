"""
QSvgStrokeStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgStrokeStyle to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QSvgStyleProperty

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QBrush, QPainter, QPen
  from . import QSvgExtraStates, QSvgNode, QSvgPaintServer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QPainter = WAIT['QPainter']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgNode = WAIT['QSvgNode']
  QSvgPaintServer = WAIT['QSvgPaintServer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgStrokeStyle(QSvgStyleProperty):
  """
  The cute side of Qt's QSvgStrokeStyle: a plain Python object standing in
  front of one C++ QSvgStrokeStyle.

  It is built on the cute 'QSvgStyleProperty', as Qt's QSvgStrokeStyle is
  built on Qt's QSvgStyleProperty, and has everything that class has.

  C++ hands a QSvgStrokeStyle around as a copy, so every C++ QSvgStrokeStyle
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSvgStrokeStyle that has a ritual and that Python
  can call so far, 19 names in all: 'apply', 'revert', 'type', 'setStroke',
  'setPaintServer', 'setDashArray', 'setDashArrayNone', 'setDashOffset',
  'setLineCap', 'setLineJoin', 'setMiterLimit', 'setOpacity', 'setWidth',
  'width', 'setVectorEffect', 'paintServer', 'setPaintStyleId',
  'paintStyleId', 'stroke'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QSvgStrokeStyle that Python can read
  are attributes, 19 in all: 'm_stroke', 'm_oldStroke', 'm_strokeOpacity',
  'm_oldStrokeOpacity', 'm_strokeDashOffset', 'm_oldStrokeDashOffset',
  'm_paintServer', 'm_paintStyleId', 'm_vectorEffect', 'm_oldVectorEffect',
  'm_strokeSet', 'm_strokeDashArraySet', 'm_strokeDashOffsetSet',
  'm_strokeLineCapSet', 'm_strokeLineJoinSet', 'm_strokeMiterLimitSet',
  'm_strokeOpacitySet', 'm_strokeWidthSet', 'm_vectorEffectSet'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgStrokeStyle::~QSvgStrokeStyle()': the destructor: Python
    removes its C++ QSvgStrokeStyle by it, and has no other use for it.
  - Qt's 'writes the data member QSvgPaintServerSharedPtr
    QSvgStrokeStyle::m_paintServer': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QSvgStrokeStyle is created at the first use, not by
    'QSvgStrokeStyle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgStrokeStyle back gives a copy the ritual made for
    Python, in a new cute QSvgStrokeStyle.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgStrokeStyle'

  #  A C++ QSvgStrokeStyle Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgStrokeStyle'

  #  Qt's '~QSvgStrokeStyle()'. Naming it makes this a value class: Python
  #  owns every C++ QSvgStrokeStyle behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QSvgStrokeStyleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgStrokeStyle, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_stroke = Field()
  m_oldStroke = Field()
  m_strokeOpacity = Field()
  m_oldStrokeOpacity = Field()
  m_strokeDashOffset = Field()
  m_oldStrokeDashOffset = Field()
  m_paintServer = Field()
  m_paintStyleId = Field()
  m_vectorEffect = Field()
  m_oldVectorEffect = Field()
  m_strokeSet = Field()
  m_strokeDashArraySet = Field()
  m_strokeDashOffsetSet = Field()
  m_strokeLineCapSet = Field()
  m_strokeLineJoinSet = Field()
  m_strokeMiterLimitSet = Field()
  m_strokeOpacitySet = Field()
  m_strokeWidthSet = Field()
  m_vectorEffectSet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_stroke.GET
  def _getM_stroke(self) -> QPen:
    """
    Reads Qt's data member 'QPen QSvgStrokeStyle::m_stroke' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgStrokeStyle. It keeps this object alive while it is held.
    """
    #  reads the data member QPen QSvgStrokeStyle::m_stroke
    address = self.uglySide.call('ritual_get_15QSvgStrokeStyle8m_stroke')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_oldStroke.GET
  def _getM_oldStroke(self) -> QPen:
    """
    Reads Qt's data member 'QPen QSvgStrokeStyle::m_oldStroke' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSvgStrokeStyle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPen QSvgStrokeStyle::m_oldStroke
    address = self.uglySide.call('ritual_get_15QSvgStrokeStyle11m_oldStroke')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_strokeOpacity.GET
  def _getM_strokeOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgStrokeStyle::m_strokeOpacity'.
    """
    #  reads the data member qreal QSvgStrokeStyle::m_strokeOpacity
    return self.uglySide.call(
        'ritual_get_15QSvgStrokeStyle15m_strokeOpacity',
    )

  @m_oldStrokeOpacity.GET
  def _getM_oldStrokeOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgStrokeStyle::m_oldStrokeOpacity'.
    """
    #  reads the data member qreal QSvgStrokeStyle::m_oldStrokeOpacity
    return self.uglySide.call(
        'ritual_get_15QSvgStrokeStyle18m_oldStrokeOpacity',
    )

  @m_strokeDashOffset.GET
  def _getM_strokeDashOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgStrokeStyle::m_strokeDashOffset'.
    """
    #  reads the data member qreal QSvgStrokeStyle::m_strokeDashOffset
    return self.uglySide.call(
        'ritual_get_15QSvgStrokeStyle18m_strokeDashOffset',
    )

  @m_oldStrokeDashOffset.GET
  def _getM_oldStrokeDashOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgStrokeStyle::m_oldStrokeDashOffset'.
    """
    #  reads the data member qreal QSvgStrokeStyle::m_oldStrokeDashOffset
    return self.uglySide.call(
        'ritual_get_15QSvgStrokeStyle21m_oldStrokeDashOffset',
    )

  @m_paintServer.GET
  def _getM_paintServer(self) -> Optional[QSvgPaintServer]:
    """
    Reads Qt's data member 'QSvgPaintServerSharedPtr
    QSvgStrokeStyle::m_paintServer'.
    """
    #  reads the data member QSvgPaintServerSharedPtr
    #      QSvgStrokeStyle::m_paintServer
    address = self.uglySide.call(
        'ritual_get_15QSvgStrokeStyle13m_paintServer',
    )
    from . import QSvgPaintServer
    return QSvgPaintServer._cuteShared(
        address,
        'QtSvg',
        'QSvgStrokeStyle__ssp_QSvgPaintServer')

  @m_paintStyleId.GET
  def _getM_paintStyleId(self) -> str:
    """
    Reads Qt's data member 'QString QSvgStrokeStyle::m_paintStyleId'.
    """
    #  reads the data member QString QSvgStrokeStyle::m_paintStyleId
    return self.uglySide.call('ritual_get_15QSvgStrokeStyle14m_paintStyleId')

  @m_vectorEffect.GET
  def _getM_vectorEffect(self) -> int:
    """
    Reads Qt's data member 'uint QSvgStrokeStyle::m_vectorEffect'.
    """
    #  reads the data member uint QSvgStrokeStyle::m_vectorEffect
    return self.uglySide.call('ritual_get_15QSvgStrokeStyle14m_vectorEffect')

  @m_oldVectorEffect.GET
  def _getM_oldVectorEffect(self) -> int:
    """
    Reads Qt's data member 'uint QSvgStrokeStyle::m_oldVectorEffect'.
    """
    #  reads the data member uint QSvgStrokeStyle::m_oldVectorEffect
    return self.uglySide.call(
        'ritual_get_15QSvgStrokeStyle17m_oldVectorEffect',
    )

  @m_strokeSet.GET
  def _getM_strokeSet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgStrokeStyle::m_strokeSet'.
    """
    #  reads the data member uint QSvgStrokeStyle::m_strokeSet
    return self.uglySide.call('ritual_get_15QSvgStrokeStyle11m_strokeSet')

  @m_strokeDashArraySet.GET
  def _getM_strokeDashArraySet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgStrokeStyle::m_strokeDashArraySet'.
    """
    #  reads the data member uint QSvgStrokeStyle::m_strokeDashArraySet
    return self.uglySide.call(
        'ritual_get_15QSvgStrokeStyle20m_strokeDashArraySet',
    )

  @m_strokeDashOffsetSet.GET
  def _getM_strokeDashOffsetSet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgStrokeStyle::m_strokeDashOffsetSet'.
    """
    #  reads the data member uint QSvgStrokeStyle::m_strokeDashOffsetSet
    return self.uglySide.call(
        'ritual_get_15QSvgStrokeStyle21m_strokeDashOffsetSet',
    )

  @m_strokeLineCapSet.GET
  def _getM_strokeLineCapSet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgStrokeStyle::m_strokeLineCapSet'.
    """
    #  reads the data member uint QSvgStrokeStyle::m_strokeLineCapSet
    return self.uglySide.call(
        'ritual_get_15QSvgStrokeStyle18m_strokeLineCapSet',
    )

  @m_strokeLineJoinSet.GET
  def _getM_strokeLineJoinSet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgStrokeStyle::m_strokeLineJoinSet'.
    """
    #  reads the data member uint QSvgStrokeStyle::m_strokeLineJoinSet
    return self.uglySide.call(
        'ritual_get_15QSvgStrokeStyle19m_strokeLineJoinSet',
    )

  @m_strokeMiterLimitSet.GET
  def _getM_strokeMiterLimitSet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgStrokeStyle::m_strokeMiterLimitSet'.
    """
    #  reads the data member uint QSvgStrokeStyle::m_strokeMiterLimitSet
    return self.uglySide.call(
        'ritual_get_15QSvgStrokeStyle21m_strokeMiterLimitSet',
    )

  @m_strokeOpacitySet.GET
  def _getM_strokeOpacitySet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgStrokeStyle::m_strokeOpacitySet'.
    """
    #  reads the data member uint QSvgStrokeStyle::m_strokeOpacitySet
    return self.uglySide.call(
        'ritual_get_15QSvgStrokeStyle18m_strokeOpacitySet',
    )

  @m_strokeWidthSet.GET
  def _getM_strokeWidthSet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgStrokeStyle::m_strokeWidthSet'.
    """
    #  reads the data member uint QSvgStrokeStyle::m_strokeWidthSet
    return self.uglySide.call(
        'ritual_get_15QSvgStrokeStyle16m_strokeWidthSet',
    )

  @m_vectorEffectSet.GET
  def _getM_vectorEffectSet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgStrokeStyle::m_vectorEffectSet'.
    """
    #  reads the data member uint QSvgStrokeStyle::m_vectorEffectSet
    return self.uglySide.call(
        'ritual_get_15QSvgStrokeStyle17m_vectorEffectSet',
    )

  def type(self) -> QSvgStyleProperty.Type:
    """
    Calls Qt's 'Type QSvgStrokeStyle::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#type

    Returns
    -------

    QSvgStyleProperty.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSvgStyleProperty.Type(number)' gives.
    """
    #  Type QSvgStrokeStyle::type() const
    ritual = 'ritual_ZNK15QSvgStrokeStyle4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QSvgStrokeStyle4typeEv'
    return QSvgStyleProperty.Type(self.uglySide.call(ritual))

  def paintServer(self) -> Optional[QSvgPaintServer]:
    """
    Calls Qt's 'QSvgPaintServer *QSvgStrokeStyle::paintServer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#paintServer

    Returns
    -------

    Optional[QSvgPaintServer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSvgPaintServer *QSvgStrokeStyle::paintServer() const
    address = self.uglySide.call(
        'ritual_ZNK15QSvgStrokeStyle11paintServerEv',
    )
    from . import QSvgPaintServer
    return QSvgPaintServer._cuteAt(address)

  def paintStyleId(self) -> str:
    """
    Calls Qt's 'QString QSvgStrokeStyle::paintStyleId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#paintStyleId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSvgStrokeStyle::paintStyleId() const
    return self.uglySide.call('ritual_ZNK15QSvgStrokeStyle12paintStyleIdEv')

  def stroke(self) -> QPen:
    """
    Calls Qt's 'QPen QSvgStrokeStyle::stroke() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#stroke

    Returns
    -------

    QPen
      A new cute QPen around the copy Qt gave back. Python owns it.
    """
    #  QPen QSvgStrokeStyle::stroke() const
    address = self.uglySide.call('ritual_ZNK15QSvgStrokeStyle6strokeEv')
    from ..QtGui import QPen
    return QPen._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_stroke.SET
  def _setM_stroke(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QSvgStrokeStyle::m_stroke'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_stroke', value, QPen)
    #  writes the data member QPen QSvgStrokeStyle::m_stroke
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle8m_stroke', self._valueOf(value),
    )

  @m_oldStroke.SET
  def _setM_oldStroke(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QSvgStrokeStyle::m_oldStroke'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_oldStroke', value, QPen)
    #  writes the data member QPen QSvgStrokeStyle::m_oldStroke
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle11m_oldStroke', self._valueOf(value),
    )

  @m_strokeOpacity.SET
  def _setM_strokeOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgStrokeStyle::m_strokeOpacity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_strokeOpacity', value, int, float)
    #  writes the data member qreal QSvgStrokeStyle::m_strokeOpacity
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle15m_strokeOpacity', value,
    )

  @m_oldStrokeOpacity.SET
  def _setM_oldStrokeOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgStrokeStyle::m_oldStrokeOpacity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_oldStrokeOpacity', value, int, float)
    #  writes the data member qreal QSvgStrokeStyle::m_oldStrokeOpacity
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle18m_oldStrokeOpacity', value,
    )

  @m_strokeDashOffset.SET
  def _setM_strokeDashOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgStrokeStyle::m_strokeDashOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_strokeDashOffset', value, int, float)
    #  writes the data member qreal QSvgStrokeStyle::m_strokeDashOffset
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle18m_strokeDashOffset', value,
    )

  @m_oldStrokeDashOffset.SET
  def _setM_oldStrokeDashOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgStrokeStyle::m_oldStrokeDashOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_oldStrokeDashOffset', value, int, float)
    #  writes the data member qreal QSvgStrokeStyle::m_oldStrokeDashOffset
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle21m_oldStrokeDashOffset', value,
    )

  @m_paintStyleId.SET
  def _setM_paintStyleId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSvgStrokeStyle::m_paintStyleId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_paintStyleId', value, str)
    #  writes the data member QString QSvgStrokeStyle::m_paintStyleId
    self.uglySide.call('ritual_set_15QSvgStrokeStyle14m_paintStyleId', value)

  @m_vectorEffect.SET
  def _setM_vectorEffect(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgStrokeStyle::m_vectorEffect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vectorEffect', value, int)
    #  writes the data member uint QSvgStrokeStyle::m_vectorEffect
    self.uglySide.call('ritual_set_15QSvgStrokeStyle14m_vectorEffect', value)

  @m_oldVectorEffect.SET
  def _setM_oldVectorEffect(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgStrokeStyle::m_oldVectorEffect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_oldVectorEffect', value, int)
    #  writes the data member uint QSvgStrokeStyle::m_oldVectorEffect
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle17m_oldVectorEffect', value,
    )

  @m_strokeSet.SET
  def _setM_strokeSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgStrokeStyle::m_strokeSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_strokeSet', value, int)
    #  writes the data member uint QSvgStrokeStyle::m_strokeSet
    self.uglySide.call('ritual_set_15QSvgStrokeStyle11m_strokeSet', value)

  @m_strokeDashArraySet.SET
  def _setM_strokeDashArraySet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgStrokeStyle::m_strokeDashArraySet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_strokeDashArraySet', value, int)
    #  writes the data member uint QSvgStrokeStyle::m_strokeDashArraySet
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle20m_strokeDashArraySet', value,
    )

  @m_strokeDashOffsetSet.SET
  def _setM_strokeDashOffsetSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgStrokeStyle::m_strokeDashOffsetSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_strokeDashOffsetSet', value, int)
    #  writes the data member uint QSvgStrokeStyle::m_strokeDashOffsetSet
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle21m_strokeDashOffsetSet', value,
    )

  @m_strokeLineCapSet.SET
  def _setM_strokeLineCapSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgStrokeStyle::m_strokeLineCapSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_strokeLineCapSet', value, int)
    #  writes the data member uint QSvgStrokeStyle::m_strokeLineCapSet
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle18m_strokeLineCapSet', value,
    )

  @m_strokeLineJoinSet.SET
  def _setM_strokeLineJoinSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgStrokeStyle::m_strokeLineJoinSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_strokeLineJoinSet', value, int)
    #  writes the data member uint QSvgStrokeStyle::m_strokeLineJoinSet
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle19m_strokeLineJoinSet', value,
    )

  @m_strokeMiterLimitSet.SET
  def _setM_strokeMiterLimitSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgStrokeStyle::m_strokeMiterLimitSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_strokeMiterLimitSet', value, int)
    #  writes the data member uint QSvgStrokeStyle::m_strokeMiterLimitSet
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle21m_strokeMiterLimitSet', value,
    )

  @m_strokeOpacitySet.SET
  def _setM_strokeOpacitySet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgStrokeStyle::m_strokeOpacitySet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_strokeOpacitySet', value, int)
    #  writes the data member uint QSvgStrokeStyle::m_strokeOpacitySet
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle18m_strokeOpacitySet', value,
    )

  @m_strokeWidthSet.SET
  def _setM_strokeWidthSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgStrokeStyle::m_strokeWidthSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_strokeWidthSet', value, int)
    #  writes the data member uint QSvgStrokeStyle::m_strokeWidthSet
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle16m_strokeWidthSet', value,
    )

  @m_vectorEffectSet.SET
  def _setM_vectorEffectSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgStrokeStyle::m_vectorEffectSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vectorEffectSet', value, int)
    #  writes the data member uint QSvgStrokeStyle::m_vectorEffectSet
    self.uglySide.call(
        'ritual_set_15QSvgStrokeStyle17m_vectorEffectSet', value,
    )

  @overload(QBrush)
  def setStroke(self, brush: QBrush) -> None:
    """
    Calls Qt's 'void QSvgStrokeStyle::setStroke(QBrush brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#setStroke

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  void QSvgStrokeStyle::setStroke(QBrush brush)
    self.uglySide.call(
        'ritual_ZN15QSvgStrokeStyle9setStrokeE6QBrush', self._valueOf(brush),
    )

  @overload(QSvgPaintServer)
  @overload(NoneType)
  def setPaintServer(self, paintServer: Optional[QSvgPaintServer]) -> None:
    """
    Calls Qt's 'void QSvgStrokeStyle::setPaintServer(QSvgPaintServerSharedPtr
    paintServer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgstrokestyle.html#setPaintServer

    Parameters
    ----------

    paintServer : Optional[QSvgPaintServer]
      Passed on as a std::shared_ptr<QSvgPaintServer> Qt shares the object
      by: the one the object holds, or, for an object Python owned alone, a
      first one, which takes the object over. None is passed on as no object.
    """
    #  void QSvgStrokeStyle::setPaintServer(QSvgPaintServerSharedPtr
    #      paintServer)
    self.uglySide.call(
        'ritual_ZN15QSvgStrokeStyle14setPaintServerESt10shared_ptrI15QSvgPa'
        'intServerE',
        self._sharedOf(paintServer, 'QtSvg',
        'QSvgStrokeStyle__ssp_QSvgPaintServer'),
    )

  @overload(QList[float])
  def setDashArray(self, dashes: QList[float]) -> None:
    """
    Calls Qt's 'void QSvgStrokeStyle::setDashArray(const QList<qreal>
    &dashes)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#setDashArray

    Parameters
    ----------

    dashes : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSvgStrokeStyle::setDashArray(const QList<qreal> &dashes)
    self.uglySide.call(
        'ritual_ZN15QSvgStrokeStyle12setDashArrayERK5QListIdE',
        self._valueOf(dashes),
    )

  def setDashArrayNone(self) -> None:
    """
    Calls Qt's 'void QSvgStrokeStyle::setDashArrayNone()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgstrokestyle.html#setDashArrayNone
    """
    #  void QSvgStrokeStyle::setDashArrayNone()
    self.uglySide.call('ritual_ZN15QSvgStrokeStyle16setDashArrayNoneEv')

  @overload(float)
  def setDashOffset(self, offset: float) -> None:
    """
    Calls Qt's 'void QSvgStrokeStyle::setDashOffset(qreal offset)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#setDashOffset

    Parameters
    ----------

    offset : float
      Passed on as it is.
    """
    #  void QSvgStrokeStyle::setDashOffset(qreal offset)
    self.uglySide.call('ritual_ZN15QSvgStrokeStyle13setDashOffsetEd', offset)

  @overload(Qt.PenCapStyle)
  def setLineCap(self, cap: Qt.PenCapStyle) -> None:
    """
    Calls Qt's 'void QSvgStrokeStyle::setLineCap(Qt::PenCapStyle cap)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#setLineCap

    Parameters
    ----------

    cap : Qt.PenCapStyle
      Passed on as its number.
    """
    #  void QSvgStrokeStyle::setLineCap(Qt::PenCapStyle cap)
    self.uglySide.call(
        'ritual_ZN15QSvgStrokeStyle10setLineCapEN2Qt11PenCapStyleE',
        cap.value,
    )

  @overload(Qt.PenJoinStyle)
  def setLineJoin(self, join: Qt.PenJoinStyle) -> None:
    """
    Calls Qt's 'void QSvgStrokeStyle::setLineJoin(Qt::PenJoinStyle join)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#setLineJoin

    Parameters
    ----------

    join : Qt.PenJoinStyle
      Passed on as its number.
    """
    #  void QSvgStrokeStyle::setLineJoin(Qt::PenJoinStyle join)
    self.uglySide.call(
        'ritual_ZN15QSvgStrokeStyle11setLineJoinEN2Qt12PenJoinStyleE',
        join.value,
    )

  @overload(float)
  def setMiterLimit(self, limit: float) -> None:
    """
    Calls Qt's 'void QSvgStrokeStyle::setMiterLimit(qreal limit)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#setMiterLimit

    Parameters
    ----------

    limit : float
      Passed on as it is.
    """
    #  void QSvgStrokeStyle::setMiterLimit(qreal limit)
    self.uglySide.call('ritual_ZN15QSvgStrokeStyle13setMiterLimitEd', limit)

  @overload(float)
  def setOpacity(self, opacity: float) -> None:
    """
    Calls Qt's 'void QSvgStrokeStyle::setOpacity(qreal opacity)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#setOpacity

    Parameters
    ----------

    opacity : float
      Passed on as it is.
    """
    #  void QSvgStrokeStyle::setOpacity(qreal opacity)
    self.uglySide.call('ritual_ZN15QSvgStrokeStyle10setOpacityEd', opacity)

  @overload(float)
  def setWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QSvgStrokeStyle::setWidth(qreal width)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#setWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QSvgStrokeStyle::setWidth(qreal width)
    self.uglySide.call('ritual_ZN15QSvgStrokeStyle8setWidthEd', width)

  @overload(bool)
  def setVectorEffect(self, nonScalingStroke: bool) -> None:
    """
    Calls Qt's 'void QSvgStrokeStyle::setVectorEffect(bool
    nonScalingStroke)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgstrokestyle.html#setVectorEffect

    Parameters
    ----------

    nonScalingStroke : bool
      Passed on as it is.
    """
    #  void QSvgStrokeStyle::setVectorEffect(bool nonScalingStroke)
    self.uglySide.call(
        'ritual_ZN15QSvgStrokeStyle15setVectorEffectEb', nonScalingStroke,
    )

  @overload(str)
  def setPaintStyleId(self, Id: str) -> None:
    """
    Calls Qt's 'void QSvgStrokeStyle::setPaintStyleId(const QString &Id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgstrokestyle.html#setPaintStyleId

    Parameters
    ----------

    Id : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgStrokeStyle::setPaintStyleId(const QString &Id)
    self.uglySide.call(
        'ritual_ZN15QSvgStrokeStyle15setPaintStyleIdERK7QString', Id,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgStrokeStyle:
    """
    Gives a new QSvgStrokeStyle made by Qt's copy constructor: a C++
    QSvgStrokeStyle of its own, which Python owns, holding what this one
    holds.
    """
    return QSvgStrokeStyle(self)

  def __deepcopy__(self, memo: dict) -> QSvgStrokeStyle:
    """As '__copy__': C++ copies a QSvgStrokeStyle whole."""
    return QSvgStrokeStyle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSvgStrokeStyle::QSvgStrokeStyle()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgstrokestyle.html#QSvgStrokeStyle
    """
    #  QSvgStrokeStyle::QSvgStrokeStyle()
    self._noteCreation(QSvgStrokeStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN15QSvgStrokeStyleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSvgStrokeStyle) -> None:
    """
    Notes what was given, for Qt's 'QSvgStrokeStyle::QSvgStrokeStyle(const
    QSvgStrokeStyle &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgstrokestyle.html#QSvgStrokeStyle

    Parameters
    ----------

    other : QSvgStrokeStyle
      Passed on as a value: Qt reads the C++ QSvgStrokeStyle, which stays
      Python's own.
    """
    #  QSvgStrokeStyle::QSvgStrokeStyle(const QSvgStrokeStyle &other)
    self._noteCreation(QSvgStrokeStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN15QSvgStrokeStyleC1ERKS_', self._valueOf(other),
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

  @overload(QPainter, QSvgNode, QSvgExtraStates)
  @overload(QPainter, NoneType, QSvgExtraStates)
  @overload(NoneType, QSvgNode, QSvgExtraStates)
  @overload(NoneType, NoneType, QSvgExtraStates)
  def apply(
      self,
      p: Optional[QPainter],
      node: Optional[QSvgNode],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgStrokeStyle::apply(QPainter *p, const QSvgNode
    *node, QSvgExtraStates &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#apply

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgStrokeStyle::apply(QPainter *p, const QSvgNode *node,
    #      QSvgExtraStates &states)
    ritual = (
        'ritual_ZN15QSvgStrokeStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtra'
        'States')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QSvgStrokeStyle5applyEP8QPainterPK8QSvgNodeR15QSv'
          'gExtraStates')
    self.uglySide.call(
        ritual,
        self._addressOf(p), self._addressOf(node), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def revert(self, p: Optional[QPainter], states: QSvgExtraStates) -> None:
    """
    Calls Qt's 'void QSvgStrokeStyle::revert(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#revert

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgStrokeStyle::revert(QPainter *p, QSvgExtraStates &states)
    ritual = 'ritual_ZN15QSvgStrokeStyle6revertEP8QPainterR15QSvgExtraStates'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QSvgStrokeStyle6revertEP8QPainterR15QSvgExtraStat'
          'es')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))

  def width(self) -> float:
    """
    Calls Qt's 'qreal QSvgStrokeStyle::width()'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstrokestyle.html#width
    """
    #  qreal QSvgStrokeStyle::width()
    return self.uglySide.call('ritual_ZN15QSvgStrokeStyle5widthEv')
