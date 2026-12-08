"""
QSvgText binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvggraphics_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSvgText to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QSvgNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QRectF, QSizeF
  from ..QtGui import QPainter
  from . import QSvgExtraStates, QSvgTspan
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QSizeF = WAIT['QSizeF']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgTspan = WAIT['QSvgTspan']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgText(QSvgNode):
  """
  The cute side of Qt's QSvgText: a plain Python object standing in front of
  one C++ QSvgText.

  It is built on the cute 'QSvgNode', as Qt's QSvgText is built on Qt's
  QSvgNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgText that has a ritual and that Python can call
  so far, 16 names in all: 'setTextArea', 'drawCommand', 'shouldDrawNode',
  'type', 'separateFillStroke', 'addTspan', 'tspans', 'addText',
  'addLineBreak', 'setWhitespaceMode', 'internalFastBounds',
  'internalBounds', 'position', 'size', 'whitespaceMode', 'draw_helper'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSvgText that Python can read are attributes, 5 in all: 'm_coord',
  'm_size', 'm_tspans', 'm_type', 'm_mode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgText::~QSvgText()': the destructor: Python never removes a C++
    QSvgText.

  What to expect
  --------------

  - The C++ QSvgText is created at the first use, not by 'QSvgText(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgText.
  """

  #  The enums Qt writes inside QSvgText, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class WhitespaceMode(CuteNum):
    """
    The enum 'QSvgText::WhitespaceMode' of Qt, with the 2 names Qt gives in
    it.
    """

    Default = Kee[int](0)
    Preserve = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgText'

  #  A C++ QSvgText Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgText'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgText, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_coord = Field()
  m_size = Field()
  m_tspans = Field()
  m_type = Field()
  m_mode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_coord.GET
  def _getM_coord(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QSvgText::m_coord' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgText. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF QSvgText::m_coord
    address = self.uglySide.call('ritual_get_8QSvgText7m_coord')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_size.GET
  def _getM_size(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QSvgText::m_size' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSvgText. It keeps this object alive while it is held.
    """
    #  reads the data member QSizeF QSvgText::m_size
    address = self.uglySide.call('ritual_get_8QSvgText6m_size')
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_tspans.GET
  def _getM_tspans(self) -> QList[QSvgTspan]:
    """
    Reads Qt's data member 'QList<QSvgTspan *> QSvgText::m_tspans' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSvgText. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSvgTspan *> QSvgText::m_tspans
    address = self.uglySide.call('ritual_get_8QSvgText8m_tspans')
    from . import QSvgTspan
    return QList[QSvgTspan]._cuteInside(address, self)

  @m_type.GET
  def _getM_type(self) -> QSvgNode.Type:
    """
    Reads Qt's data member 'QSvgNode::Type QSvgText::m_type'.
    """
    #  reads the data member Type QSvgText::m_type
    return QSvgNode.Type(self.uglySide.call('ritual_get_8QSvgText6m_type'))

  @m_mode.GET
  def _getM_mode(self) -> WhitespaceMode:
    """
    Reads Qt's data member 'QSvgText::WhitespaceMode QSvgText::m_mode'.
    """
    #  reads the data member WhitespaceMode QSvgText::m_mode
    return QSvgText.WhitespaceMode(self.uglySide.call(
        'ritual_get_8QSvgText6m_mode',
    ))

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def shouldDrawNode(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> bool:
    """
    Calls Qt's 'bool QSvgText::shouldDrawNode(QPainter *p, QSvgExtraStates
    &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#shouldDrawNode

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QSvgText::shouldDrawNode(QPainter *p, QSvgExtraStates &states)
    #      const
    ritual = (
        'ritual_ZNK8QSvgText14shouldDrawNodeEP8QPainterR15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8QSvgText14shouldDrawNodeEP8QPainterR15QSvgExtraSt'
          'ates')
    return self.uglySide.call(
        ritual, self._addressOf(p), self._addressOf(states),
    )

  def type(self) -> QSvgNode.Type:
    """
    Calls Qt's 'Type QSvgText::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#type

    Returns
    -------

    QSvgNode.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSvgNode.Type(number)'
      gives.
    """
    #  Type QSvgText::type() const
    ritual = 'ritual_ZNK8QSvgText4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK8QSvgText4typeEv'
    return QSvgNode.Type(self.uglySide.call(ritual))

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def separateFillStroke(
      self,
      a0: Optional[QPainter],
      a1: QSvgExtraStates,
  ) -> bool:
    """
    Calls Qt's 'bool QSvgText::separateFillStroke(const QPainter *a0, const
    QSvgExtraStates &a1) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#separateFillStroke

    Parameters
    ----------

    a0 : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : QSvgExtraStates
      Passed on as a value: Qt reads the C++ QSvgExtraStates, which stays
      Python's own.
    """
    #  bool QSvgText::separateFillStroke(const QPainter *a0, const
    #      QSvgExtraStates &a1) const
    ritual = (
        'ritual_ZNK8QSvgText18separateFillStrokeEPK8QPainterRK15QSvgExtraSt'
        'ates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8QSvgText18separateFillStrokeEPK8QPainterRK15QSvgE'
          'xtraStates')
    return self.uglySide.call(ritual, self._addressOf(a0), self._valueOf(a1))

  def tspans(self) -> QList[QSvgTspan]:
    """
    Calls Qt's 'const QList<QSvgTspan *> QSvgText::tspans() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#tspans

    Returns
    -------

    QList[QSvgTspan]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QSvgTspan *> QSvgText::tspans() const
    address = self.uglySide.call('ritual_ZNK8QSvgText6tspansEv')
    from . import QSvgTspan
    return QList[QSvgTspan]._cuteOwning(address)

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def internalFastBounds(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgText::internalFastBounds(QPainter *p,
    QSvgExtraStates &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#internalFastBounds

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
    #  QRectF QSvgText::internalFastBounds(QPainter *p, QSvgExtraStates
    #      &states) const
    ritual = (
        'ritual_ZNK8QSvgText18internalFastBoundsEP8QPainterR15QSvgExtraStat'
        'es')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8QSvgText18internalFastBoundsEP8QPainterR15QSvgExt'
          'raStates')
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
    Calls Qt's 'QRectF QSvgText::internalBounds(QPainter *p, QSvgExtraStates
    &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#internalBounds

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
    #  QRectF QSvgText::internalBounds(QPainter *p, QSvgExtraStates &states)
    #      const
    ritual = (
        'ritual_ZNK8QSvgText14internalBoundsEP8QPainterR15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8QSvgText14internalBoundsEP8QPainterR15QSvgExtraSt'
          'ates')
    address = self.uglySide.call(
        ritual, self._addressOf(p), self._addressOf(states),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def position(self) -> QPointF:
    """
    Calls Qt's 'QPointF QSvgText::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#position

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QSvgText::position() const
    address = self.uglySide.call('ritual_ZNK8QSvgText8positionEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def size(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QSvgText::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#size

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QSvgText::size() const
    address = self.uglySide.call('ritual_ZNK8QSvgText4sizeEv')
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def whitespaceMode(self) -> WhitespaceMode:
    """
    Calls Qt's 'WhitespaceMode QSvgText::whitespaceMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#whitespaceMode

    Returns
    -------

    WhitespaceMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'WhitespaceMode(number)'
      gives.
    """
    #  WhitespaceMode QSvgText::whitespaceMode() const
    return QSvgText.WhitespaceMode(self.uglySide.call(
        'ritual_ZNK8QSvgText14whitespaceModeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_coord.SET
  def _setM_coord(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QSvgText::m_coord'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_coord', value, QPointF)
    #  writes the data member QPointF QSvgText::m_coord
    self.uglySide.call(
        'ritual_set_8QSvgText7m_coord', self._valueOf(value, 'QPointF'),
    )

  @m_size.SET
  def _setM_size(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QSvgText::m_size'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_size', value, QSizeF)
    #  writes the data member QSizeF QSvgText::m_size
    self.uglySide.call('ritual_set_8QSvgText6m_size', self._valueOf(value))

  @m_tspans.SET
  def _setM_tspans(self, value: QList[QSvgTspan]) -> None:
    """
    Writes Qt's data member 'QList<QSvgTspan *> QSvgText::m_tspans'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSvgTspan
    if isinstance(value, (list, tuple)):
      value = QList[QSvgTspan](value)
    if not isinstance(value, QList[QSvgTspan]):
      raise TypeException('m_tspans', value, QList[QSvgTspan])
    #  writes the data member QList<QSvgTspan *> QSvgText::m_tspans
    self.uglySide.call('ritual_set_8QSvgText8m_tspans', self._valueOf(value))

  @m_type.SET
  def _setM_type(self, value: QSvgNode.Type) -> None:
    """
    Writes Qt's data member 'QSvgNode::Type QSvgText::m_type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSvgNode.Type):
      raise TypeException('m_type', value, QSvgNode.Type)
    #  writes the data member Type QSvgText::m_type
    self.uglySide.call('ritual_set_8QSvgText6m_type', value.value)

  @m_mode.SET
  def _setM_mode(self, value: WhitespaceMode) -> None:
    """
    Writes Qt's data member 'QSvgText::WhitespaceMode QSvgText::m_mode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSvgText.WhitespaceMode):
      raise TypeException('m_mode', value, QSvgText.WhitespaceMode)
    #  writes the data member WhitespaceMode QSvgText::m_mode
    self.uglySide.call('ritual_set_8QSvgText6m_mode', value.value)

  @overload(QSizeF)
  def setTextArea(self, size: QSizeF) -> None:
    """
    Calls Qt's 'void QSvgText::setTextArea(const QSizeF &size)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#setTextArea

    Parameters
    ----------

    size : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QSvgText::setTextArea(const QSizeF &size)
    self.uglySide.call(
        'ritual_ZN8QSvgText11setTextAreaERK6QSizeF', self._valueOf(size),
    )

  @overload(WhitespaceMode)
  def setWhitespaceMode(self, mode: WhitespaceMode) -> None:
    """
    Calls Qt's 'void QSvgText::setWhitespaceMode(WhitespaceMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#setWhitespaceMode

    Parameters
    ----------

    mode : WhitespaceMode
      Passed on as its number.
    """
    #  void QSvgText::setWhitespaceMode(WhitespaceMode mode)
    self.uglySide.call(
        'ritual_ZN8QSvgText17setWhitespaceModeENS_14WhitespaceModeE',
        mode.value,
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

  @overload(QSvgNode, QPointF)
  @overload(NoneType, QPointF)
  def __init__(self, parent: Optional[QSvgNode], coord: QPointF) -> None:
    """
    Notes what was given, for Qt's 'QSvgText::QSvgText(QSvgNode *parent,
    const QPointF &coord)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#QSvgText

    Parameters
    ----------

    parent : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    coord : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  QSvgText::QSvgText(QSvgNode *parent, const QPointF &coord)
    self._noteCreation(QSvgText, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN8QSvgTextC1EP8QSvgNodeRK7QPointF',
        self._addressOf(parent), self._valueOf(coord, 'QPointF'),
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
    Calls Qt's 'void QSvgText::drawCommand(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#drawCommand

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgText::drawCommand(QPainter *p, QSvgExtraStates &states)
    ritual = 'ritual_ZN8QSvgText11drawCommandEP8QPainterR15QSvgExtraStates'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN8QSvgText11drawCommandEP8QPainterR15QSvgExtraStates')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))

  @overload(QSvgTspan)
  @overload(NoneType)
  def addTspan(self, tspan: Optional[QSvgTspan]) -> None:
    """
    Calls Qt's 'void QSvgText::addTspan(QSvgTspan *tspan)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#addTspan

    Parameters
    ----------

    tspan : Optional[QSvgTspan]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSvgText::addTspan(QSvgTspan *tspan)
    self.uglySide.call(
        'ritual_ZN8QSvgText8addTspanEP9QSvgTspan', self._addressOf(tspan),
    )

  @overload(str)
  def addText(self, text: str) -> None:
    """
    Calls Qt's 'void QSvgText::addText(QStringView text)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#addText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgText::addText(QStringView text)
    self.uglySide.call('ritual_ZN8QSvgText7addTextE11QStringView', text)

  def addLineBreak(self) -> None:
    """
    Calls Qt's 'void QSvgText::addLineBreak()'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#addLineBreak
    """
    #  void QSvgText::addLineBreak()
    self.uglySide.call('ritual_ZN8QSvgText12addLineBreakEv')

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  @overload(QPainter, QSvgExtraStates, QRectF)
  @overload(QPainter, QSvgExtraStates, NoneType)
  @overload(NoneType, QSvgExtraStates, QRectF)
  @overload(NoneType, QSvgExtraStates, NoneType)
  def draw_helper(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
      boundingRect: Optional[QRectF] = None,
  ) -> None:
    """
    Calls Qt's 'void QSvgText::draw_helper(QPainter *p, QSvgExtraStates
    &states, QRectF *boundingRect) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtext.html#draw_helper

    Parameters
    ----------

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
    #  void QSvgText::draw_helper(QPainter *p, QSvgExtraStates &states,
    #      QRectF *boundingRect) const
    self.uglySide.call(
        'ritual_ZNK8QSvgText11draw_helperEP8QPainterR15QSvgExtraStatesP6QRe'
        'ctF',
        self._addressOf(p), self._addressOf(states),
        self._addressOf(boundingRect),
    )
