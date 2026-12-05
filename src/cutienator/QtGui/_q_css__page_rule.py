"""
QCss::PageRule binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::PageRule to be private: it declares the class in a header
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


class PageRule(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::PageRule: a plain Python object standing in
  front of one C++ QCss::PageRule.

  C++ hands a QCss::PageRule around as a copy, so every C++ QCss::PageRule
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCss::PageRule yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCss::PageRule that Python
  can read are attributes, 2 in all: 'selector', 'declarations'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::PageRule::~PageRule()': the destructor: Python removes its
    C++ QCss::PageRule by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::PageRule is created at the first use, not by
    'QCss::PageRule(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::PageRule back gives a copy the ritual made for
    Python, in a new cute QCss::PageRule.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::PageRule'

  #  Qt's '~QCss::PageRule()'. Naming it makes this a value class: Python
  #  owns every C++ QCss::PageRule behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN4QCss8PageRuleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::PageRule, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  selector = Field()
  declarations = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @selector.GET
  def _getSelector(self) -> str:
    """
    Reads Qt's data member 'QString QCss::PageRule::selector'.
    """
    #  reads the data member QString QCss::PageRule::selector
    return self.uglySide.call('ritual_get_4QCss8PageRule8selector')

  @declarations.GET
  def _getDeclarations(self) -> QList[QCss.Declaration]:
    """
    Reads Qt's data member 'QList<QCss::Declaration>
    QCss::PageRule::declarations' in place: what it gives stands for the
    member itself, and a change made through it changes this QCss::PageRule.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<Declaration> QCss::PageRule::declarations
    address = self.uglySide.call('ritual_get_4QCss8PageRule12declarations')
    return QList[QCss.Declaration]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @selector.SET
  def _setSelector(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCss::PageRule::selector'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('selector', value, str)
    #  writes the data member QString QCss::PageRule::selector
    self.uglySide.call('ritual_set_4QCss8PageRule8selector', value)

  @declarations.SET
  def _setDeclarations(self, value: QList[QCss.Declaration]) -> None:
    """
    Writes Qt's data member 'QList<QCss::Declaration>
    QCss::PageRule::declarations'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.Declaration](value)
    if not isinstance(value, QList[QCss.Declaration]):
      raise TypeException('declarations', value, QList[QCss.Declaration])
    #  writes the data member QList<Declaration> QCss::PageRule::declarations
    self.uglySide.call(
        'ritual_set_4QCss8PageRule12declarations', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PageRule:
    """
    Gives a new QCss::PageRule made by Qt's copy constructor: a C++
    QCss::PageRule of its own, which Python owns, holding what this one
    holds.
    """
    return PageRule(self)

  def __deepcopy__(self, memo: dict) -> PageRule:
    """As '__copy__': C++ copies a QCss::PageRule whole."""
    return PageRule(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::PageRule::PageRule()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-pagerule.html#PageRule
    """
    #  QCss::PageRule::PageRule()
    self._noteCreation(PageRule, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss8PageRuleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: PageRule) -> None:
    """
    Notes what was given, for Qt's 'QCss::PageRule::PageRule(const
    QCss::PageRule &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-pagerule.html#PageRule

    Parameters
    ----------

    other : PageRule
      Passed on as a value: Qt reads the C++ QCss::PageRule, which stays
      Python's own.
    """
    #  QCss::PageRule::PageRule(const QCss::PageRule &other)
    self._noteCreation(PageRule, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss8PageRuleC1ERKS0_', self._valueOf(other),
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


#  Qt's 'QList<QCss::PageRule>': the list of QCss::PageRule, which
#  'QList[PageRule]' gives. It is made here, so that there is one as soon as
#  there can be a QCss::PageRule.
QList.createSpecialization(
    PageRule, 'value',
    make='ritual_list_make_QCss__PageRule',
    add='ritual_list_add_QCss__PageRule',
    size='ritual_list_size_QCss__PageRule',
    at='ritual_list_at_QCss__PageRule',
    drop='ritual_list_drop_QCss__PageRule',
)
