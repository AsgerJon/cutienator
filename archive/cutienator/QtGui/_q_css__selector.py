"""
QCss::Selector binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::Selector to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple


class Selector(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::Selector: a plain Python object standing in
  front of one C++ QCss::Selector.

  C++ hands a QCss::Selector around as a copy, so every C++ QCss::Selector
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCss::Selector that has a ritual and that Python can
  call so far, 3 names in all: 'specificity', 'pseudoClass', 'pseudoElement'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QCss::Selector that Python can read are attributes, 1 in all:
  'basicSelectors'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::Selector::~Selector()': the destructor: Python removes its
    C++ QCss::Selector by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::Selector is created at the first use, not by
    'QCss::Selector(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::Selector back gives a copy the ritual made for
    Python, in a new cute QCss::Selector.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::Selector'

  #  Qt's '~QCss::Selector()'. Naming it makes this a value class: Python
  #  owns every C++ QCss::Selector behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN4QCss8SelectorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::Selector, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  basicSelectors = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @basicSelectors.GET
  def _getBasicSelectors(self) -> QList[QCss.BasicSelector]:
    """
    Reads Qt's data member 'QList<QCss::BasicSelector>
    QCss::Selector::basicSelectors' in place: what it gives stands for the
    member itself, and a change made through it changes this QCss::Selector.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<BasicSelector>
    #      QCss::Selector::basicSelectors
    address = self.uglySide.call('ritual_get_4QCss8Selector14basicSelectors')
    return QList[QCss.BasicSelector]._cuteInside(address, self)

  def specificity(self) -> int:
    """
    Calls Qt's 'int QCss::Selector::specificity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-selector.html#specificity
    """
    #  int QCss::Selector::specificity() const
    return self.uglySide.call('ritual_ZNK4QCss8Selector11specificityEv')

  def pseudoClass(self) -> Tuple[int, int]:
    """
    Calls Qt's 'quint64 QCss::Selector::pseudoClass(quint64 *negated) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-selector.html#pseudoClass

    Returns
    -------

    Tuple[int, int]
      What Qt gave back. Then what Qt left in 'negated'.
    """
    #  quint64 QCss::Selector::pseudoClass(quint64 *negated) const
    negated = ctypes.c_ulonglong()
    given = self.uglySide.call(
        'ritual_ZNK4QCss8Selector11pseudoClassEPy',
        ctypes.addressof(negated),
    )
    return given, negated.value

  def pseudoElement(self) -> str:
    """
    Calls Qt's 'QString QCss::Selector::pseudoElement() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-selector.html#pseudoElement

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCss::Selector::pseudoElement() const
    return self.uglySide.call('ritual_ZNK4QCss8Selector13pseudoElementEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @basicSelectors.SET
  def _setBasicSelectors(self, value: QList[QCss.BasicSelector]) -> None:
    """
    Writes Qt's data member 'QList<QCss::BasicSelector>
    QCss::Selector::basicSelectors'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.BasicSelector](value)
    if not isinstance(value, QList[QCss.BasicSelector]):
      raise TypeException('basicSelectors', value, QList[QCss.BasicSelector])
    #  writes the data member QList<BasicSelector>
    #      QCss::Selector::basicSelectors
    self.uglySide.call(
        'ritual_set_4QCss8Selector14basicSelectors', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Selector:
    """
    Gives a new QCss::Selector made by Qt's copy constructor: a C++
    QCss::Selector of its own, which Python owns, holding what this one
    holds.
    """
    return Selector(self)

  def __deepcopy__(self, memo: dict) -> Selector:
    """As '__copy__': C++ copies a QCss::Selector whole."""
    return Selector(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::Selector::Selector()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-selector.html#Selector
    """
    #  QCss::Selector::Selector()
    self._noteCreation(Selector, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss8SelectorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Selector) -> None:
    """
    Notes what was given, for Qt's 'QCss::Selector::Selector(const
    QCss::Selector &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-selector.html#Selector

    Parameters
    ----------

    other : Selector
      Passed on as a value: Qt reads the C++ QCss::Selector, which stays
      Python's own.
    """
    #  QCss::Selector::Selector(const QCss::Selector &other)
    self._noteCreation(Selector, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss8SelectorC1ERKS0_', self._valueOf(other),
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


#  Qt's 'QList<QCss::Selector>': the list of QCss::Selector, which
#  'QList[Selector]' gives. It is made here, so that there is one as soon as
#  there can be a QCss::Selector.
QList.createSpecialization(
    Selector, 'value',
    make='ritual_list_make_QCss__Selector',
    add='ritual_list_add_QCss__Selector',
    size='ritual_list_size_QCss__Selector',
    at='ritual_list_at_QCss__Selector',
    drop='ritual_list_drop_QCss__Selector',
)
