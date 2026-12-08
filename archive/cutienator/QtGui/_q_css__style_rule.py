"""
QCss::StyleRule binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::StyleRule to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class StyleRule(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::StyleRule: a plain Python object standing in
  front of one C++ QCss::StyleRule.

  C++ hands a QCss::StyleRule around as a copy, so every C++ QCss::StyleRule
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCss::StyleRule yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCss::StyleRule that Python
  can read are attributes, 3 in all: 'selectors', 'declarations', 'order';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::StyleRule::~StyleRule()': the destructor: Python removes its
    C++ QCss::StyleRule by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::StyleRule is created at the first use, not by
    'QCss::StyleRule(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::StyleRule back gives a copy the ritual made for
    Python, in a new cute QCss::StyleRule.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::StyleRule'

  #  Qt's '~QCss::StyleRule()'. Naming it makes this a value class: Python
  #  owns every C++ QCss::StyleRule behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN4QCss9StyleRuleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::StyleRule, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  selectors = Field()
  declarations = Field()
  order = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @selectors.GET
  def _getSelectors(self) -> QList[QCss.Selector]:
    """
    Reads Qt's data member 'QList<QCss::Selector> QCss::StyleRule::selectors'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QCss::StyleRule. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<Selector> QCss::StyleRule::selectors
    address = self.uglySide.call('ritual_get_4QCss9StyleRule9selectors')
    return QList[QCss.Selector]._cuteInside(address, self)

  @declarations.GET
  def _getDeclarations(self) -> QList[QCss.Declaration]:
    """
    Reads Qt's data member 'QList<QCss::Declaration>
    QCss::StyleRule::declarations' in place: what it gives stands for the
    member itself, and a change made through it changes this QCss::StyleRule.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<Declaration> QCss::StyleRule::declarations
    address = self.uglySide.call('ritual_get_4QCss9StyleRule12declarations')
    return QList[QCss.Declaration]._cuteInside(address, self)

  @order.GET
  def _getOrder(self) -> int:
    """
    Reads Qt's data member 'int QCss::StyleRule::order'.
    """
    #  reads the data member int QCss::StyleRule::order
    return self.uglySide.call('ritual_get_4QCss9StyleRule5order')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @selectors.SET
  def _setSelectors(self, value: QList[QCss.Selector]) -> None:
    """
    Writes Qt's data member 'QList<QCss::Selector>
    QCss::StyleRule::selectors'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.Selector](value)
    if not isinstance(value, QList[QCss.Selector]):
      raise TypeException('selectors', value, QList[QCss.Selector])
    #  writes the data member QList<Selector> QCss::StyleRule::selectors
    self.uglySide.call(
        'ritual_set_4QCss9StyleRule9selectors', self._valueOf(value),
    )

  @declarations.SET
  def _setDeclarations(self, value: QList[QCss.Declaration]) -> None:
    """
    Writes Qt's data member 'QList<QCss::Declaration>
    QCss::StyleRule::declarations'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.Declaration](value)
    if not isinstance(value, QList[QCss.Declaration]):
      raise TypeException('declarations', value, QList[QCss.Declaration])
    #  writes the data member QList<Declaration>
    #      QCss::StyleRule::declarations
    self.uglySide.call(
        'ritual_set_4QCss9StyleRule12declarations', self._valueOf(value),
    )

  @order.SET
  def _setOrder(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCss::StyleRule::order'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('order', value, int)
    #  writes the data member int QCss::StyleRule::order
    self.uglySide.call('ritual_set_4QCss9StyleRule5order', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> StyleRule:
    """
    Gives a new QCss::StyleRule made by Qt's copy constructor: a C++
    QCss::StyleRule of its own, which Python owns, holding what this one
    holds.
    """
    return StyleRule(self)

  def __deepcopy__(self, memo: dict) -> StyleRule:
    """As '__copy__': C++ copies a QCss::StyleRule whole."""
    return StyleRule(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::StyleRule::StyleRule()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-stylerule.html#StyleRule
    """
    #  QCss::StyleRule::StyleRule()
    self._noteCreation(StyleRule, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss9StyleRuleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: StyleRule) -> None:
    """
    Notes what was given, for Qt's 'QCss::StyleRule::StyleRule(const
    QCss::StyleRule &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-stylerule.html#StyleRule

    Parameters
    ----------

    other : StyleRule
      Passed on as a value: Qt reads the C++ QCss::StyleRule, which stays
      Python's own.
    """
    #  QCss::StyleRule::StyleRule(const QCss::StyleRule &other)
    self._noteCreation(StyleRule, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss9StyleRuleC1ERKS0_', self._valueOf(other),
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


#  Qt's 'QList<QCss::StyleRule>': the list of QCss::StyleRule, which
#  'QList[StyleRule]' gives. It is made here, so that there is one as soon as
#  there can be a QCss::StyleRule.
QList.createSpecialization(
    StyleRule, 'value',
    make='ritual_list_make_QCss__StyleRule',
    add='ritual_list_add_QCss__StyleRule',
    size='ritual_list_size_QCss__StyleRule',
    at='ritual_list_at_QCss__StyleRule',
    drop='ritual_list_drop_QCss__StyleRule',
)
