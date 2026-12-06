"""
QSvgFillStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgFillStyle to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QSvgStyleProperty

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QBrush, QPainter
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


class QSvgFillStyle(QSvgStyleProperty):
  """
  The cute side of Qt's QSvgFillStyle: a plain Python object standing in
  front of one C++ QSvgFillStyle.

  It is built on the cute 'QSvgStyleProperty', as Qt's QSvgFillStyle is built
  on Qt's QSvgStyleProperty, and has everything that class has.

  C++ hands a QSvgFillStyle around as a copy, so every C++ QSvgFillStyle
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSvgFillStyle that has a ritual and that Python can
  call so far, 13 names in all: 'apply', 'revert', 'type', 'setFillRule',
  'setFillOpacity', 'setPaintServer', 'setBrush', 'qbrush', 'fillOpacity',
  'fillRule', 'paintServer', 'setPaintStyleId', 'paintStyleId'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSvgFillStyle that Python can read are attributes, 11 in all: 'm_fill',
  'm_oldFill', 'm_paintServer', 'm_fillRule', 'm_oldFillRule',
  'm_fillOpacity', 'm_oldFillOpacity', 'm_paintStyleId', 'm_fillRuleSet',
  'm_fillOpacitySet', 'm_fillSet'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgFillStyle::~QSvgFillStyle()': the destructor: Python removes
    its C++ QSvgFillStyle by it, and has no other use for it.
  - Qt's 'writes the data member QSvgPaintServerSharedPtr
    QSvgFillStyle::m_paintServer': a data member of a type Python has no way
    to hand over yet.

  What to expect
  --------------

  - The C++ QSvgFillStyle is created at the first use, not by
    'QSvgFillStyle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgFillStyle back gives a copy the ritual made for
    Python, in a new cute QSvgFillStyle.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgFillStyle'

  #  A C++ QSvgFillStyle Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgFillStyle'

  #  Qt's '~QSvgFillStyle()'. Naming it makes this a value class: Python owns
  #  every C++ QSvgFillStyle behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QSvgFillStyleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgFillStyle, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_fill = Field()
  m_oldFill = Field()
  m_paintServer = Field()
  m_fillRule = Field()
  m_oldFillRule = Field()
  m_fillOpacity = Field()
  m_oldFillOpacity = Field()
  m_paintStyleId = Field()
  m_fillRuleSet = Field()
  m_fillOpacitySet = Field()
  m_fillSet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fill.GET
  def _getM_fill(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QSvgFillStyle::m_fill' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgFillStyle. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush QSvgFillStyle::m_fill
    address = self.uglySide.call('ritual_get_13QSvgFillStyle6m_fill')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_oldFill.GET
  def _getM_oldFill(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QSvgFillStyle::m_oldFill' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSvgFillStyle. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush QSvgFillStyle::m_oldFill
    address = self.uglySide.call('ritual_get_13QSvgFillStyle9m_oldFill')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_paintServer.GET
  def _getM_paintServer(self) -> Optional[QSvgPaintServer]:
    """
    Reads Qt's data member 'QSvgPaintServerSharedPtr
    QSvgFillStyle::m_paintServer'.
    """
    #  reads the data member QSvgPaintServerSharedPtr
    #      QSvgFillStyle::m_paintServer
    address = self.uglySide.call('ritual_get_13QSvgFillStyle13m_paintServer')
    from . import QSvgPaintServer
    return QSvgPaintServer._cuteShared(
        address,
        'QtSvg',
        'QSvgFillStyle__ssp_QSvgPaintServer')

  @m_fillRule.GET
  def _getM_fillRule(self) -> Qt.FillRule:
    """
    Reads Qt's data member 'Qt::FillRule QSvgFillStyle::m_fillRule'.
    """
    #  reads the data member Qt::FillRule QSvgFillStyle::m_fillRule
    return Qt.FillRule(self.uglySide.call(
        'ritual_get_13QSvgFillStyle10m_fillRule',
    ))

  @m_oldFillRule.GET
  def _getM_oldFillRule(self) -> Qt.FillRule:
    """
    Reads Qt's data member 'Qt::FillRule QSvgFillStyle::m_oldFillRule'.
    """
    #  reads the data member Qt::FillRule QSvgFillStyle::m_oldFillRule
    return Qt.FillRule(self.uglySide.call(
        'ritual_get_13QSvgFillStyle13m_oldFillRule',
    ))

  @m_fillOpacity.GET
  def _getM_fillOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgFillStyle::m_fillOpacity'.
    """
    #  reads the data member qreal QSvgFillStyle::m_fillOpacity
    return self.uglySide.call('ritual_get_13QSvgFillStyle13m_fillOpacity')

  @m_oldFillOpacity.GET
  def _getM_oldFillOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgFillStyle::m_oldFillOpacity'.
    """
    #  reads the data member qreal QSvgFillStyle::m_oldFillOpacity
    return self.uglySide.call('ritual_get_13QSvgFillStyle16m_oldFillOpacity')

  @m_paintStyleId.GET
  def _getM_paintStyleId(self) -> str:
    """
    Reads Qt's data member 'QString QSvgFillStyle::m_paintStyleId'.
    """
    #  reads the data member QString QSvgFillStyle::m_paintStyleId
    return self.uglySide.call('ritual_get_13QSvgFillStyle14m_paintStyleId')

  @m_fillRuleSet.GET
  def _getM_fillRuleSet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgFillStyle::m_fillRuleSet'.
    """
    #  reads the data member uint QSvgFillStyle::m_fillRuleSet
    return self.uglySide.call('ritual_get_13QSvgFillStyle13m_fillRuleSet')

  @m_fillOpacitySet.GET
  def _getM_fillOpacitySet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgFillStyle::m_fillOpacitySet'.
    """
    #  reads the data member uint QSvgFillStyle::m_fillOpacitySet
    return self.uglySide.call('ritual_get_13QSvgFillStyle16m_fillOpacitySet')

  @m_fillSet.GET
  def _getM_fillSet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgFillStyle::m_fillSet'.
    """
    #  reads the data member uint QSvgFillStyle::m_fillSet
    return self.uglySide.call('ritual_get_13QSvgFillStyle9m_fillSet')

  def type(self) -> QSvgStyleProperty.Type:
    """
    Calls Qt's 'Type QSvgFillStyle::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#type

    Returns
    -------

    QSvgStyleProperty.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSvgStyleProperty.Type(number)' gives.
    """
    #  Type QSvgFillStyle::type() const
    ritual = 'ritual_ZNK13QSvgFillStyle4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QSvgFillStyle4typeEv'
    return QSvgStyleProperty.Type(self.uglySide.call(ritual))

  def qbrush(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QSvgFillStyle::qbrush() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#qbrush

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QSvgFillStyle::qbrush() const
    address = self.uglySide.call('ritual_ZNK13QSvgFillStyle6qbrushEv')
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  def fillOpacity(self) -> float:
    """
    Calls Qt's 'qreal QSvgFillStyle::fillOpacity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#fillOpacity
    """
    #  qreal QSvgFillStyle::fillOpacity() const
    return self.uglySide.call('ritual_ZNK13QSvgFillStyle11fillOpacityEv')

  def fillRule(self) -> Qt.FillRule:
    """
    Calls Qt's 'Qt::FillRule QSvgFillStyle::fillRule() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#fillRule

    Returns
    -------

    Qt.FillRule
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.FillRule(number)'
      gives.
    """
    #  Qt::FillRule QSvgFillStyle::fillRule() const
    return Qt.FillRule(self.uglySide.call(
        'ritual_ZNK13QSvgFillStyle8fillRuleEv',
    ))

  def paintServer(self) -> Optional[QSvgPaintServer]:
    """
    Calls Qt's 'QSvgPaintServer *QSvgFillStyle::paintServer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#paintServer

    Returns
    -------

    Optional[QSvgPaintServer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSvgPaintServer *QSvgFillStyle::paintServer() const
    address = self.uglySide.call('ritual_ZNK13QSvgFillStyle11paintServerEv')
    from . import QSvgPaintServer
    return QSvgPaintServer._cuteAt(address)

  def paintStyleId(self) -> str:
    """
    Calls Qt's 'QString QSvgFillStyle::paintStyleId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#paintStyleId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSvgFillStyle::paintStyleId() const
    return self.uglySide.call('ritual_ZNK13QSvgFillStyle12paintStyleIdEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fill.SET
  def _setM_fill(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QSvgFillStyle::m_fill'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_fill', value, QBrush)
    #  writes the data member QBrush QSvgFillStyle::m_fill
    self.uglySide.call(
        'ritual_set_13QSvgFillStyle6m_fill', self._valueOf(value),
    )

  @m_oldFill.SET
  def _setM_oldFill(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QSvgFillStyle::m_oldFill'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_oldFill', value, QBrush)
    #  writes the data member QBrush QSvgFillStyle::m_oldFill
    self.uglySide.call(
        'ritual_set_13QSvgFillStyle9m_oldFill', self._valueOf(value),
    )

  @m_fillRule.SET
  def _setM_fillRule(self, value: Qt.FillRule) -> None:
    """
    Writes Qt's data member 'Qt::FillRule QSvgFillStyle::m_fillRule'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.FillRule):
      raise TypeException('m_fillRule', value, Qt.FillRule)
    #  writes the data member Qt::FillRule QSvgFillStyle::m_fillRule
    self.uglySide.call('ritual_set_13QSvgFillStyle10m_fillRule', value.value)

  @m_oldFillRule.SET
  def _setM_oldFillRule(self, value: Qt.FillRule) -> None:
    """
    Writes Qt's data member 'Qt::FillRule QSvgFillStyle::m_oldFillRule'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.FillRule):
      raise TypeException('m_oldFillRule', value, Qt.FillRule)
    #  writes the data member Qt::FillRule QSvgFillStyle::m_oldFillRule
    self.uglySide.call(
        'ritual_set_13QSvgFillStyle13m_oldFillRule', value.value,
    )

  @m_fillOpacity.SET
  def _setM_fillOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgFillStyle::m_fillOpacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_fillOpacity', value, int, float)
    #  writes the data member qreal QSvgFillStyle::m_fillOpacity
    self.uglySide.call('ritual_set_13QSvgFillStyle13m_fillOpacity', value)

  @m_oldFillOpacity.SET
  def _setM_oldFillOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgFillStyle::m_oldFillOpacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_oldFillOpacity', value, int, float)
    #  writes the data member qreal QSvgFillStyle::m_oldFillOpacity
    self.uglySide.call('ritual_set_13QSvgFillStyle16m_oldFillOpacity', value)

  @m_paintStyleId.SET
  def _setM_paintStyleId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSvgFillStyle::m_paintStyleId'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_paintStyleId', value, str)
    #  writes the data member QString QSvgFillStyle::m_paintStyleId
    self.uglySide.call('ritual_set_13QSvgFillStyle14m_paintStyleId', value)

  @m_fillRuleSet.SET
  def _setM_fillRuleSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgFillStyle::m_fillRuleSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_fillRuleSet', value, int)
    #  writes the data member uint QSvgFillStyle::m_fillRuleSet
    self.uglySide.call('ritual_set_13QSvgFillStyle13m_fillRuleSet', value)

  @m_fillOpacitySet.SET
  def _setM_fillOpacitySet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgFillStyle::m_fillOpacitySet'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_fillOpacitySet', value, int)
    #  writes the data member uint QSvgFillStyle::m_fillOpacitySet
    self.uglySide.call('ritual_set_13QSvgFillStyle16m_fillOpacitySet', value)

  @m_fillSet.SET
  def _setM_fillSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgFillStyle::m_fillSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_fillSet', value, int)
    #  writes the data member uint QSvgFillStyle::m_fillSet
    self.uglySide.call('ritual_set_13QSvgFillStyle9m_fillSet', value)

  @overload(Qt.FillRule)
  def setFillRule(self, f: Qt.FillRule) -> None:
    """
    Calls Qt's 'void QSvgFillStyle::setFillRule(Qt::FillRule f)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#setFillRule

    Parameters
    ----------

    f : Qt.FillRule
      Passed on as its number.
    """
    #  void QSvgFillStyle::setFillRule(Qt::FillRule f)
    self.uglySide.call(
        'ritual_ZN13QSvgFillStyle11setFillRuleEN2Qt8FillRuleE', f.value,
    )

  @overload(float)
  def setFillOpacity(self, opacity: float) -> None:
    """
    Calls Qt's 'void QSvgFillStyle::setFillOpacity(qreal opacity)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#setFillOpacity

    Parameters
    ----------

    opacity : float
      Passed on as it is.
    """
    #  void QSvgFillStyle::setFillOpacity(qreal opacity)
    self.uglySide.call('ritual_ZN13QSvgFillStyle14setFillOpacityEd', opacity)

  @overload(QSvgPaintServer)
  @overload(NoneType)
  def setPaintServer(self, paintServer: Optional[QSvgPaintServer]) -> None:
    """
    Calls Qt's 'void QSvgFillStyle::setPaintServer(QSvgPaintServerSharedPtr
    paintServer)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#setPaintServer

    Parameters
    ----------

    paintServer : Optional[QSvgPaintServer]
      Passed on as a std::shared_ptr<QSvgPaintServer> Qt shares the object
      by: the one the object holds, or, for an object Python owned alone, a
      first one, which takes the object over. None is passed on as no object.
    """
    #  void QSvgFillStyle::setPaintServer(QSvgPaintServerSharedPtr
    #      paintServer)
    self.uglySide.call(
        'ritual_ZN13QSvgFillStyle14setPaintServerESt10shared_ptrI15QSvgPain'
        'tServerE',
        self._sharedOf(paintServer, 'QtSvg',
        'QSvgFillStyle__ssp_QSvgPaintServer'),
    )

  @overload(QBrush)
  def setBrush(self, brush: QBrush) -> None:
    """
    Calls Qt's 'void QSvgFillStyle::setBrush(QBrush brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#setBrush

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  void QSvgFillStyle::setBrush(QBrush brush)
    self.uglySide.call(
        'ritual_ZN13QSvgFillStyle8setBrushE6QBrush', self._valueOf(brush),
    )

  @overload(str)
  def setPaintStyleId(self, Id: str) -> None:
    """
    Calls Qt's 'void QSvgFillStyle::setPaintStyleId(const QString &Id)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#setPaintStyleId

    Parameters
    ----------

    Id : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgFillStyle::setPaintStyleId(const QString &Id)
    self.uglySide.call(
        'ritual_ZN13QSvgFillStyle15setPaintStyleIdERK7QString', Id,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgFillStyle:
    """
    Gives a new QSvgFillStyle made by Qt's copy constructor: a C++
    QSvgFillStyle of its own, which Python owns, holding what this one holds.
    """
    return QSvgFillStyle(self)

  def __deepcopy__(self, memo: dict) -> QSvgFillStyle:
    """As '__copy__': C++ copies a QSvgFillStyle whole."""
    return QSvgFillStyle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSvgFillStyle::QSvgFillStyle()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#QSvgFillStyle
    """
    #  QSvgFillStyle::QSvgFillStyle()
    self._noteCreation(QSvgFillStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN13QSvgFillStyleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSvgFillStyle) -> None:
    """
    Notes what was given, for Qt's 'QSvgFillStyle::QSvgFillStyle(const
    QSvgFillStyle &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#QSvgFillStyle

    Parameters
    ----------

    other : QSvgFillStyle
      Passed on as a value: Qt reads the C++ QSvgFillStyle, which stays
      Python's own.
    """
    #  QSvgFillStyle::QSvgFillStyle(const QSvgFillStyle &other)
    self._noteCreation(QSvgFillStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN13QSvgFillStyleC1ERKS_', self._valueOf(other),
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
    Calls Qt's 'void QSvgFillStyle::apply(QPainter *p, const QSvgNode *node,
    QSvgExtraStates &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#apply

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
    #  void QSvgFillStyle::apply(QPainter *p, const QSvgNode *node,
    #      QSvgExtraStates &states)
    ritual = (
        'ritual_ZN13QSvgFillStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraSt'
        'ates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13QSvgFillStyle5applyEP8QPainterPK8QSvgNodeR15QSvgE'
          'xtraStates')
    self.uglySide.call(
        ritual,
        self._addressOf(p), self._addressOf(node), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def revert(self, p: Optional[QPainter], states: QSvgExtraStates) -> None:
    """
    Calls Qt's 'void QSvgFillStyle::revert(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfillstyle.html#revert

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgFillStyle::revert(QPainter *p, QSvgExtraStates &states)
    ritual = 'ritual_ZN13QSvgFillStyle6revertEP8QPainterR15QSvgExtraStates'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13QSvgFillStyle6revertEP8QPainterR15QSvgExtraStates')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))
