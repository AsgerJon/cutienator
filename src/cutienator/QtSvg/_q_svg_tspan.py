"""
QSvgTspan binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvggraphics_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSvgTspan to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QSvgNode, QSvgText

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QPainter
  from . import QSvgExtraStates
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QSvgExtraStates = WAIT['QSvgExtraStates']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgTspan(QSvgNode):
  """
  The cute side of Qt's QSvgTspan: a plain Python object standing in front of
  one C++ QSvgTspan.

  It is built on the cute 'QSvgNode', as Qt's QSvgTspan is built on Qt's
  QSvgNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgTspan that has a ritual and that Python can call
  so far, 7 names in all: 'type', 'drawCommand', 'addText', 'text',
  'isTspan', 'setWhitespaceMode', 'whitespaceMode'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QSvgTspan that
  Python can read are attributes, 3 in all: 'm_text', 'm_mode', 'm_isTspan';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgTspan::~QSvgTspan()': the destructor: Python never removes a
    C++ QSvgTspan.

  What to expect
  --------------

  - The C++ QSvgTspan is created at the first use, not by 'QSvgTspan(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgTspan.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgTspan'

  #  What C++ makes a QSvgTspan of, unasked, where a QSvgTspan is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QSvgTspan is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QSvgNode',)

  #  A C++ QSvgTspan Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgTspan'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgTspan, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_text = Field()
  m_mode = Field()
  m_isTspan = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString QSvgTspan::m_text'.
    """
    #  reads the data member QString QSvgTspan::m_text
    return self.uglySide.call('ritual_get_9QSvgTspan6m_text')

  @m_mode.GET
  def _getM_mode(self) -> QSvgText.WhitespaceMode:
    """
    Reads Qt's data member 'QSvgText::WhitespaceMode QSvgTspan::m_mode'.
    """
    #  reads the data member QSvgText::WhitespaceMode QSvgTspan::m_mode
    return QSvgText.WhitespaceMode(self.uglySide.call(
        'ritual_get_9QSvgTspan6m_mode',
    ))

  @m_isTspan.GET
  def _getM_isTspan(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgTspan::m_isTspan'.
    """
    #  reads the data member bool QSvgTspan::m_isTspan
    return self.uglySide.call('ritual_get_9QSvgTspan9m_isTspan')

  def type(self) -> QSvgNode.Type:
    """
    Calls Qt's 'Type QSvgTspan::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtspan.html#type

    Returns
    -------

    QSvgNode.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSvgNode.Type(number)'
      gives.
    """
    #  Type QSvgTspan::type() const
    ritual = 'ritual_ZNK9QSvgTspan4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QSvgTspan4typeEv'
    return QSvgNode.Type(self.uglySide.call(ritual))

  def text(self) -> str:
    """
    Calls Qt's 'const QString &QSvgTspan::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtspan.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &QSvgTspan::text() const
    return self.uglySide.call('ritual_ZNK9QSvgTspan4textEv')

  def isTspan(self) -> bool:
    """
    Calls Qt's 'bool QSvgTspan::isTspan() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtspan.html#isTspan
    """
    #  bool QSvgTspan::isTspan() const
    return self.uglySide.call('ritual_ZNK9QSvgTspan7isTspanEv')

  def whitespaceMode(self) -> QSvgText.WhitespaceMode:
    """
    Calls Qt's 'QSvgText::WhitespaceMode QSvgTspan::whitespaceMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtspan.html#whitespaceMode

    Returns
    -------

    QSvgText.WhitespaceMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSvgText.WhitespaceMode(number)' gives.
    """
    #  QSvgText::WhitespaceMode QSvgTspan::whitespaceMode() const
    return QSvgText.WhitespaceMode(self.uglySide.call(
        'ritual_ZNK9QSvgTspan14whitespaceModeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSvgTspan::m_text'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString QSvgTspan::m_text
    self.uglySide.call('ritual_set_9QSvgTspan6m_text', value)

  @m_mode.SET
  def _setM_mode(self, value: QSvgText.WhitespaceMode) -> None:
    """
    Writes Qt's data member 'QSvgText::WhitespaceMode QSvgTspan::m_mode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSvgText.WhitespaceMode):
      raise TypeException('m_mode', value, QSvgText.WhitespaceMode)
    #  writes the data member QSvgText::WhitespaceMode QSvgTspan::m_mode
    self.uglySide.call('ritual_set_9QSvgTspan6m_mode', value.value)

  @m_isTspan.SET
  def _setM_isTspan(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSvgTspan::m_isTspan'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isTspan', value, bool)
    #  writes the data member bool QSvgTspan::m_isTspan
    self.uglySide.call('ritual_set_9QSvgTspan9m_isTspan', value)

  @overload(QSvgText.WhitespaceMode)
  def setWhitespaceMode(self, mode: QSvgText.WhitespaceMode) -> None:
    """
    Calls Qt's 'void QSvgTspan::setWhitespaceMode(QSvgText::WhitespaceMode
    mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtspan.html#setWhitespaceMode

    Parameters
    ----------

    mode : QSvgText.WhitespaceMode
      Passed on as its number.
    """
    #  void QSvgTspan::setWhitespaceMode(QSvgText::WhitespaceMode mode)
    self.uglySide.call(
        'ritual_ZN9QSvgTspan17setWhitespaceModeEN8QSvgText14WhitespaceModeE',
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

  @overload(QSvgNode)
  @overload(NoneType)
  @overload(QSvgNode, bool)
  @overload(NoneType, bool)
  def __init__(
      self,
      parent: Optional[QSvgNode],
      isProperTspan: bool = True,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSvgTspan::QSvgTspan(QSvgNode *parent,
    bool isProperTspan)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtspan.html#QSvgTspan

    Parameters
    ----------

    parent : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isProperTspan : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  QSvgTspan::QSvgTspan(QSvgNode *parent, bool isProperTspan)
    self._noteCreation(QSvgTspan, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN9QSvgTspanC1EP8QSvgNodeb',
        self._addressOf(parent), isProperTspan,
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
    Calls Qt's 'void QSvgTspan::drawCommand(QPainter *a0, QSvgExtraStates
    &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtspan.html#drawCommand

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgTspan::drawCommand(QPainter *a0, QSvgExtraStates &a1)
    ritual = 'ritual_ZN9QSvgTspan11drawCommandEP8QPainterR15QSvgExtraStates'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QSvgTspan11drawCommandEP8QPainterR15QSvgExtraState'
          's')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))

  @overload(str)
  def addText(self, text: str) -> None:
    """
    Calls Qt's 'void QSvgTspan::addText(QStringView text)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtspan.html#addText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgTspan::addText(QStringView text)
    self.uglySide.call('ritual_ZN9QSvgTspan7addTextE11QStringView', text)


#  Qt's 'QList<QSvgTspan *>': the list of QSvgTspan, which 'QList[QSvgTspan]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QSvgTspan.
QList.createSpecialization(
    QSvgTspan, 'address',
    make='ritual_list_make_QSvgTspan_ptr',
    add='ritual_list_add_QSvgTspan_ptr',
    size='ritual_list_size_QSvgTspan_ptr',
    at='ritual_list_at_QSvgTspan_ptr',
    drop='ritual_list_drop_QSvgTspan_ptr',
)
