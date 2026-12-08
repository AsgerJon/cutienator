"""
LegendLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/legendlayout_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means LegendLayout to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from ..QtWidgets import QGraphicsLayout, QGraphicsLayoutItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QRectF, QSizeF
  from . import QLegend
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLegend = WAIT['QLegend']
  QRectF = WAIT['QRectF']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class LegendLayout(QGraphicsLayout):
  """
  The cute side of Qt's LegendLayout: a plain Python object standing in front
  of one C++ LegendLayout.

  It is built on the cute 'QGraphicsLayout', as Qt's LegendLayout is built on
  Qt's QGraphicsLayout, and has everything that class has.

  What exists
  -----------

  Every function of Qt's LegendLayout that has a ritual and that Python can
  call so far, 11 names in all: 'setGeometry', 'setOffset', 'offset',
  'invalidate', 'sizeHint', 'count', 'itemAt', 'removeAt',
  'setAttachedGeometry', 'setDettachedGeometry', 'widthLongerThan'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  LegendLayout that Python can read are attributes, 9 in all: 'm_legend',
  'm_offsetX', 'm_offsetY', 'm_minOffsetX', 'm_minOffsetY', 'm_maxOffsetX',
  'm_maxOffsetY', 'm_width', 'm_height'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'LegendLayout::~LegendLayout()': the destructor: Python never
    removes a C++ LegendLayout.

  What to expect
  --------------

  - The C++ LegendLayout is created at the first use, not by
    'LegendLayout(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ LegendLayout.
  """

  #  The classes Qt writes inside LegendLayout, each a class in here as in
  #  C++.

  class LegendWidthStruct(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's LegendLayout::LegendWidthStruct: a plain Python
    object standing in front of one C++ LegendLayout::LegendWidthStruct.

    C++ hands a LegendLayout::LegendWidthStruct around as a copy, so every
    C++ LegendLayout::LegendWidthStruct behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's LegendLayout::LegendWidthStruct yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    LegendLayout::LegendWidthStruct that Python can read are attributes, 2 in
    all: 'item', 'width'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'LegendLayout::LegendWidthStruct::~LegendWidthStruct()': the
      destructor: Python removes its C++ LegendLayout::LegendWidthStruct by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ LegendLayout::LegendWidthStruct is created at the first use,
      not by 'LegendLayout::LegendWidthStruct(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a LegendLayout::LegendWidthStruct back gives a copy
      the ritual made for Python, in a new cute
      LegendLayout::LegendWidthStruct.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'LegendLayout::LegendWidthStruct'

    #  Qt's '~LegendLayout::LegendWidthStruct()'. Naming it makes this a
    #  value class: Python owns every C++ LegendLayout::LegendWidthStruct
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12LegendLayout17LegendWidthStructD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's LegendLayout::LegendWidthStruct, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    item = Field()
    width = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.GET
    def _getItem(self) -> Optional[LegendMarkerItem]:
      """
      Reads Qt's data member 'LegendMarkerItem *
      LegendLayout::LegendWidthStruct::item'.
      """
      #  reads the data member LegendMarkerItem *
      #      LegendLayout::LegendWidthStruct::item
      address = self.uglySide.call(
          'ritual_get_12LegendLayout17LegendWidthStruct4item',
      )
      from . import LegendMarkerItem
      return LegendMarkerItem._cuteAt(address)

    @width.GET
    def _getWidth(self) -> float:
      """
      Reads Qt's data member 'qreal LegendLayout::LegendWidthStruct::width'.
      """
      #  reads the data member qreal LegendLayout::LegendWidthStruct::width
      return self.uglySide.call(
          'ritual_get_12LegendLayout17LegendWidthStruct5width',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.SET
    def _setItem(self, value: LegendMarkerItem) -> None:
      """
      Writes Qt's data member 'LegendMarkerItem *
      LegendLayout::LegendWidthStruct::item'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import LegendMarkerItem
      if not isinstance(value, (LegendMarkerItem, NoneType)):
        raise TypeException('item', value, LegendMarkerItem, NoneType)
      #  writes the data member LegendMarkerItem *
      #      LegendLayout::LegendWidthStruct::item
      self.uglySide.call(
          'ritual_set_12LegendLayout17LegendWidthStruct4item',
          self._addressOf(value),
      )

    @width.SET
    def _setWidth(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal LegendLayout::LegendWidthStruct::width'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('width', value, int, float)
      #  writes the data member qreal LegendLayout::LegendWidthStruct::width
      self.uglySide.call(
          'ritual_set_12LegendLayout17LegendWidthStruct5width', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LegendWidthStruct:
      """
      Gives a new LegendLayout::LegendWidthStruct made by Qt's copy
      constructor: a C++ LegendLayout::LegendWidthStruct of its own, which
      Python owns, holding what this one holds.
      """
      return LegendLayout.LegendWidthStruct(self)

    def __deepcopy__(self, memo: dict) -> LegendWidthStruct:
      """As '__copy__': C++ copies a LegendLayout::LegendWidthStruct whole."""
      return LegendLayout.LegendWidthStruct(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'LegendLayout::LegendWidthStruct::LegendWidthStruct()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/legendlayout-legendwidthstruct.html
      """
      #  LegendLayout::LegendWidthStruct::LegendWidthStruct()
      self._noteCreation(
          LegendLayout.LegendWidthStruct, lambda: Rituals.callFrom(
              'QtCharts', 'ritual_ZN12LegendLayout17LegendWidthStructC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: LegendLayout.LegendWidthStruct) -> None:
      """
      Notes what was given, for Qt's
      'LegendLayout::LegendWidthStruct::LegendWidthStruct(const
      LegendLayout::LegendWidthStruct &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/legendlayout-legendwidthstruct.html

      Parameters
      ----------

      other : LegendLayout.LegendWidthStruct
        Passed on as a value: Qt reads the C++
        LegendLayout::LegendWidthStruct, which stays Python's own.
      """
      #  LegendLayout::LegendWidthStruct::LegendWidthStruct(const
      #      LegendLayout::LegendWidthStruct &other)
      self._noteCreation(
          LegendLayout.LegendWidthStruct, lambda: Rituals.callFrom(
              'QtCharts',
              'ritual_ZN12LegendLayout17LegendWidthStructC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(LegendWidthStruct, LegendWidthStruct)
  @overload(LegendWidthStruct, NoneType)
  @overload(NoneType, LegendWidthStruct)
  @overload(NoneType, NoneType)
  def widthLongerThan(
      item1: Optional[LegendWidthStruct],
      item2: Optional[LegendWidthStruct],
  ) -> bool:
    """
    Calls Qt's 'bool LegendLayout::widthLongerThan(const LegendWidthStruct
    *item1, const LegendWidthStruct *item2)'.

    Qt's own words: https://doc.qt.io/qt-6/legendlayout.html#widthLongerThan

    Parameters
    ----------

    item1 : Optional[LegendWidthStruct]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item2 : Optional[LegendWidthStruct]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool LegendLayout::widthLongerThan(const LegendWidthStruct *item1,
    #      const LegendWidthStruct *item2)
    return Rituals.callFrom(
        'QtCharts',
        'ritual_ZN12LegendLayout15widthLongerThanEPKNS_17LegendWidthStructE'
        'S2_',
        CuteMixin._addressOf(item1), CuteMixin._addressOf(item2),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'LegendLayout'

  #  What C++ makes a LegendLayout of, unasked, where a LegendLayout is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a LegendLayout is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QLegend',)

  #  A C++ LegendLayout Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_LegendLayout'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's LegendLayout, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_legend = Field()
  m_offsetX = Field()
  m_offsetY = Field()
  m_minOffsetX = Field()
  m_minOffsetY = Field()
  m_maxOffsetX = Field()
  m_maxOffsetY = Field()
  m_width = Field()
  m_height = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_legend.GET
  def _getM_legend(self) -> Optional[QLegend]:
    """
    Reads Qt's data member 'QLegend * LegendLayout::m_legend'.
    """
    #  reads the data member QLegend * LegendLayout::m_legend
    address = self.uglySide.call('ritual_get_12LegendLayout8m_legend')
    from . import QLegend
    return QLegend._cuteAt(address)

  @m_offsetX.GET
  def _getM_offsetX(self) -> float:
    """
    Reads Qt's data member 'qreal LegendLayout::m_offsetX'.
    """
    #  reads the data member qreal LegendLayout::m_offsetX
    return self.uglySide.call('ritual_get_12LegendLayout9m_offsetX')

  @m_offsetY.GET
  def _getM_offsetY(self) -> float:
    """
    Reads Qt's data member 'qreal LegendLayout::m_offsetY'.
    """
    #  reads the data member qreal LegendLayout::m_offsetY
    return self.uglySide.call('ritual_get_12LegendLayout9m_offsetY')

  @m_minOffsetX.GET
  def _getM_minOffsetX(self) -> float:
    """
    Reads Qt's data member 'qreal LegendLayout::m_minOffsetX'.
    """
    #  reads the data member qreal LegendLayout::m_minOffsetX
    return self.uglySide.call('ritual_get_12LegendLayout12m_minOffsetX')

  @m_minOffsetY.GET
  def _getM_minOffsetY(self) -> float:
    """
    Reads Qt's data member 'qreal LegendLayout::m_minOffsetY'.
    """
    #  reads the data member qreal LegendLayout::m_minOffsetY
    return self.uglySide.call('ritual_get_12LegendLayout12m_minOffsetY')

  @m_maxOffsetX.GET
  def _getM_maxOffsetX(self) -> float:
    """
    Reads Qt's data member 'qreal LegendLayout::m_maxOffsetX'.
    """
    #  reads the data member qreal LegendLayout::m_maxOffsetX
    return self.uglySide.call('ritual_get_12LegendLayout12m_maxOffsetX')

  @m_maxOffsetY.GET
  def _getM_maxOffsetY(self) -> float:
    """
    Reads Qt's data member 'qreal LegendLayout::m_maxOffsetY'.
    """
    #  reads the data member qreal LegendLayout::m_maxOffsetY
    return self.uglySide.call('ritual_get_12LegendLayout12m_maxOffsetY')

  @m_width.GET
  def _getM_width(self) -> float:
    """
    Reads Qt's data member 'qreal LegendLayout::m_width'.
    """
    #  reads the data member qreal LegendLayout::m_width
    return self.uglySide.call('ritual_get_12LegendLayout7m_width')

  @m_height.GET
  def _getM_height(self) -> float:
    """
    Reads Qt's data member 'qreal LegendLayout::m_height'.
    """
    #  reads the data member qreal LegendLayout::m_height
    return self.uglySide.call('ritual_get_12LegendLayout8m_height')

  def offset(self) -> QPointF:
    """
    Calls Qt's 'QPointF LegendLayout::offset() const'.

    Qt's own words: https://doc.qt.io/qt-6/legendlayout.html#offset

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF LegendLayout::offset() const
    address = self.uglySide.call('ritual_ZNK12LegendLayout6offsetEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(Qt.SizeHint)
  @overload(Qt.SizeHint, QSizeF)
  def sizeHint(
      self,
      which: Qt.SizeHint,
      constraint: Optional[QSizeF] = None,
  ) -> QSizeF:
    """
    Calls Qt's 'QSizeF LegendLayout::sizeHint(Qt::SizeHint which, const
    QSizeF &constraint) const'.

    Qt's own words: https://doc.qt.io/qt-6/legendlayout.html#sizeHint

    Parameters
    ----------

    which : Qt.SizeHint
      Passed on as its number.

    constraint : Optional[QSizeF]
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own. May be left out, as in Qt: a new 'QSizeF()' is then passed on.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF LegendLayout::sizeHint(Qt::SizeHint which, const QSizeF
    #      &constraint) const
    if constraint is None:
      from ..QtCore import QSizeF
      constraint = QSizeF()
    ritual = 'ritual_ZNK12LegendLayout8sizeHintEN2Qt8SizeHintERK6QSizeF'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK12LegendLayout8sizeHintEN2Qt8SizeHintERK6QSizeF')
    address = self.uglySide.call(
        ritual, which.value, self._valueOf(constraint),
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def count(self) -> int:
    """
    Calls Qt's 'int LegendLayout::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/legendlayout.html#count
    """
    #  int LegendLayout::count() const
    ritual = 'ritual_ZNK12LegendLayout5countEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12LegendLayout5countEv'
    return self.uglySide.call(ritual)

  @overload(int)
  def itemAt(self, a0: int) -> Optional[QGraphicsLayoutItem]:
    """
    Calls Qt's 'QGraphicsLayoutItem *LegendLayout::itemAt(int a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/legendlayout.html#itemAt

    Parameters
    ----------

    a0 : int
      Passed on as it is.

    Returns
    -------

    Optional[QGraphicsLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsLayoutItem *LegendLayout::itemAt(int a0) const
    ritual = 'ritual_ZNK12LegendLayout6itemAtEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12LegendLayout6itemAtEi'
    address = self.uglySide.call(ritual, a0)
    return QGraphicsLayoutItem._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_legend.SET
  def _setM_legend(self, value: QLegend) -> None:
    """
    Writes Qt's data member 'QLegend * LegendLayout::m_legend'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QLegend
    if not isinstance(value, (QLegend, NoneType)):
      raise TypeException('m_legend', value, QLegend, NoneType)
    #  writes the data member QLegend * LegendLayout::m_legend
    self.uglySide.call(
        'ritual_set_12LegendLayout8m_legend', self._addressOf(value),
    )

  @m_offsetX.SET
  def _setM_offsetX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LegendLayout::m_offsetX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_offsetX', value, int, float)
    #  writes the data member qreal LegendLayout::m_offsetX
    self.uglySide.call('ritual_set_12LegendLayout9m_offsetX', value)

  @m_offsetY.SET
  def _setM_offsetY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LegendLayout::m_offsetY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_offsetY', value, int, float)
    #  writes the data member qreal LegendLayout::m_offsetY
    self.uglySide.call('ritual_set_12LegendLayout9m_offsetY', value)

  @m_minOffsetX.SET
  def _setM_minOffsetX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LegendLayout::m_minOffsetX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minOffsetX', value, int, float)
    #  writes the data member qreal LegendLayout::m_minOffsetX
    self.uglySide.call('ritual_set_12LegendLayout12m_minOffsetX', value)

  @m_minOffsetY.SET
  def _setM_minOffsetY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LegendLayout::m_minOffsetY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minOffsetY', value, int, float)
    #  writes the data member qreal LegendLayout::m_minOffsetY
    self.uglySide.call('ritual_set_12LegendLayout12m_minOffsetY', value)

  @m_maxOffsetX.SET
  def _setM_maxOffsetX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LegendLayout::m_maxOffsetX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxOffsetX', value, int, float)
    #  writes the data member qreal LegendLayout::m_maxOffsetX
    self.uglySide.call('ritual_set_12LegendLayout12m_maxOffsetX', value)

  @m_maxOffsetY.SET
  def _setM_maxOffsetY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LegendLayout::m_maxOffsetY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxOffsetY', value, int, float)
    #  writes the data member qreal LegendLayout::m_maxOffsetY
    self.uglySide.call('ritual_set_12LegendLayout12m_maxOffsetY', value)

  @m_width.SET
  def _setM_width(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LegendLayout::m_width'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_width', value, int, float)
    #  writes the data member qreal LegendLayout::m_width
    self.uglySide.call('ritual_set_12LegendLayout7m_width', value)

  @m_height.SET
  def _setM_height(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LegendLayout::m_height'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_height', value, int, float)
    #  writes the data member qreal LegendLayout::m_height
    self.uglySide.call('ritual_set_12LegendLayout8m_height', value)

  @overload(QRectF)
  def setGeometry(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void LegendLayout::setGeometry(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/legendlayout.html#setGeometry

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void LegendLayout::setGeometry(const QRectF &rect)
    ritual = 'ritual_ZN12LegendLayout11setGeometryERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12LegendLayout11setGeometryERK6QRectF'
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(float, float)
  def setOffset(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void LegendLayout::setOffset(qreal x, qreal y)'.

    Qt's own words: https://doc.qt.io/qt-6/legendlayout.html#setOffset

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void LegendLayout::setOffset(qreal x, qreal y)
    self.uglySide.call('ritual_ZN12LegendLayout9setOffsetEdd', x, y)

  @overload(QRectF)
  def setAttachedGeometry(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void LegendLayout::setAttachedGeometry(const QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/legendlayout.html#setAttachedGeometry

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void LegendLayout::setAttachedGeometry(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN12LegendLayout19setAttachedGeometryERK6QRectF',
        self._valueOf(rect),
    )

  @overload(QRectF)
  def setDettachedGeometry(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void LegendLayout::setDettachedGeometry(const QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/legendlayout.html#setDettachedGeometry

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void LegendLayout::setDettachedGeometry(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN12LegendLayout20setDettachedGeometryERK6QRectF',
        self._valueOf(rect),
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

  @overload(QLegend)
  @overload(NoneType)
  def __init__(self, legend: Optional[QLegend]) -> None:
    """
    Notes what was given, for Qt's 'LegendLayout::LegendLayout(QLegend
    *legend)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/legendlayout.html#LegendLayout

    Parameters
    ----------

    legend : Optional[QLegend]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  LegendLayout::LegendLayout(QLegend *legend)
    self._noteCreation(LegendLayout, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN12LegendLayoutC1EP7QLegend',
        self._addressOf(legend),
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

  def invalidate(self) -> None:
    """
    Calls Qt's 'void LegendLayout::invalidate()'.

    Qt's own words: https://doc.qt.io/qt-6/legendlayout.html#invalidate
    """
    #  void LegendLayout::invalidate()
    ritual = 'ritual_ZN12LegendLayout10invalidateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12LegendLayout10invalidateEv'
    self.uglySide.call(ritual)

  @overload(int)
  def removeAt(self, a0: int) -> None:
    """
    Calls Qt's 'void LegendLayout::removeAt(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/legendlayout.html#removeAt

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void LegendLayout::removeAt(int a0)
    ritual = 'ritual_ZN12LegendLayout8removeAtEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12LegendLayout8removeAtEi'
    self.uglySide.call(ritual, a0)
