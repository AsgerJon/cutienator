"""
QSimplexConstraint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qsimplex_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSimplexConstraint to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSimplexConstraint(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSimplexConstraint: a plain Python object standing in
  front of one C++ QSimplexConstraint.

  What exists
  -----------

  Every function of Qt's QSimplexConstraint that has a ritual and that Python
  can call so far, 2 names in all: 'invert', 'isSatisfied'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QSimplexConstraint that Python can read are attributes, 4 in all:
  'variables', 'constant', 'ratio', 'artificial'; see the section
  'NAMESPACE'.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QSimplexConstraint is created at the first use, not by
    'QSimplexConstraint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSimplexConstraint.
  """

  #  The enums Qt writes inside QSimplexConstraint, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Ratio(CuteNum):
    """
    The enum 'QSimplexConstraint::Ratio' of Qt, with the 3 names Qt gives in
    it.
    """

    LessOrEqual = Kee[int](0)
    Equal = Kee[int](1)
    MoreOrEqual = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSimplexConstraint'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSimplexConstraint, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  variables = Field()
  constant = Field()
  ratio = Field()
  artificial = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @variables.GET
  def _getVariables(self) -> QHash[QSimplexVariable, float]:
    """
    Reads Qt's data member 'QHash<QSimplexVariable *, qreal>
    QSimplexConstraint::variables' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSimplexConstraint. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QSimplexVariable *, qreal>
    #      QSimplexConstraint::variables
    address = self.uglySide.call('ritual_get_18QSimplexConstraint9variables')
    from . import QSimplexVariable
    return QHash[QSimplexVariable, float]._cuteInside(address, self)

  @constant.GET
  def _getConstant(self) -> float:
    """
    Reads Qt's data member 'qreal QSimplexConstraint::constant'.
    """
    #  reads the data member qreal QSimplexConstraint::constant
    return self.uglySide.call('ritual_get_18QSimplexConstraint8constant')

  @ratio.GET
  def _getRatio(self) -> Ratio:
    """
    Reads Qt's data member 'QSimplexConstraint::Ratio
    QSimplexConstraint::ratio'.
    """
    #  reads the data member Ratio QSimplexConstraint::ratio
    return QSimplexConstraint.Ratio(self.uglySide.call(
        'ritual_get_18QSimplexConstraint5ratio',
    ))

  @artificial.GET
  def _getArtificial(self) -> Optional[QConcreteSimplexVariable]:
    """
    Reads Qt's data member 'QConcreteSimplexVariable *
    QSimplexConstraint::artificial'.
    """
    #  reads the data member QConcreteSimplexVariable *
    #      QSimplexConstraint::artificial
    address = self.uglySide.call(
        'ritual_get_18QSimplexConstraint10artificial',
    )
    from . import QConcreteSimplexVariable
    return QConcreteSimplexVariable._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @variables.SET
  def _setVariables(self, value: QHash[QSimplexVariable, float]) -> None:
    """
    Writes Qt's data member 'QHash<QSimplexVariable *, qreal>
    QSimplexConstraint::variables'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSimplexVariable
    if isinstance(value, (list, tuple)):
      value = QHash[QSimplexVariable, float](value)
    if not isinstance(value, QHash[QSimplexVariable, float]):
      raise TypeException('variables', value, QHash[QSimplexVariable, float])
    #  writes the data member QHash<QSimplexVariable *, qreal>
    #      QSimplexConstraint::variables
    self.uglySide.call(
        'ritual_set_18QSimplexConstraint9variables', self._valueOf(value),
    )

  @constant.SET
  def _setConstant(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSimplexConstraint::constant'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('constant', value, int, float)
    #  writes the data member qreal QSimplexConstraint::constant
    self.uglySide.call('ritual_set_18QSimplexConstraint8constant', value)

  @ratio.SET
  def _setRatio(self, value: Ratio) -> None:
    """
    Writes Qt's data member 'QSimplexConstraint::Ratio
    QSimplexConstraint::ratio'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QSimplexConstraint.Ratio):
      raise TypeException('ratio', value, QSimplexConstraint.Ratio)
    #  writes the data member Ratio QSimplexConstraint::ratio
    self.uglySide.call('ritual_set_18QSimplexConstraint5ratio', value.value)

  @artificial.SET
  def _setArtificial(self, value: QConcreteSimplexVariable) -> None:
    """
    Writes Qt's data member 'QConcreteSimplexVariable *
    QSimplexConstraint::artificial'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QConcreteSimplexVariable
    if not isinstance(value, (QConcreteSimplexVariable, NoneType)):
      raise TypeException(
          'artificial', value, QConcreteSimplexVariable, NoneType)
    #  writes the data member QConcreteSimplexVariable *
    #      QSimplexConstraint::artificial
    self.uglySide.call(
        'ritual_set_18QSimplexConstraint10artificial',
        self._addressOf(value),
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
    'QSimplexConstraint::QSimplexConstraint()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsimplexconstraint.html#QSimplexConstraint
    """
    #  QSimplexConstraint::QSimplexConstraint()
    self._noteCreation(QSimplexConstraint, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QSimplexConstraintC1Ev',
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

  def invert(self) -> None:
    """
    Calls Qt's 'void QSimplexConstraint::invert()'.

    Qt's own words: https://doc.qt.io/qt-6/qsimplexconstraint.html#invert
    """
    #  void QSimplexConstraint::invert()
    self.uglySide.call('ritual_ZN18QSimplexConstraint6invertEv')

  def isSatisfied(self) -> bool:
    """
    Calls Qt's 'bool QSimplexConstraint::isSatisfied()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsimplexconstraint.html#isSatisfied
    """
    #  bool QSimplexConstraint::isSatisfied()
    return self.uglySide.call('ritual_ZN18QSimplexConstraint11isSatisfiedEv')


#  Qt's 'QList<QSimplexConstraint *>': the list of QSimplexConstraint, which
#  'QList[QSimplexConstraint]' gives. It is made here, so that there is one
#  as soon as there can be a QSimplexConstraint.
QList.createSpecialization(
    QSimplexConstraint, 'address',
    make='ritual_list_make_QSimplexConstraint_ptr',
    add='ritual_list_add_QSimplexConstraint_ptr',
    size='ritual_list_size_QSimplexConstraint_ptr',
    at='ritual_list_at_QSimplexConstraint_ptr',
    drop='ritual_list_drop_QSimplexConstraint_ptr',
)
