"""
QCss::AnimationRule binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::AnimationRule to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class AnimationRule(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::AnimationRule: a plain Python object standing
  in front of one C++ QCss::AnimationRule.

  C++ hands a QCss::AnimationRule around as a copy, so every C++
  QCss::AnimationRule behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCss::AnimationRule yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QCss::AnimationRule that
  Python can read are attributes, 2 in all: 'animName', 'ruleSets'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::AnimationRule::~AnimationRule()': the destructor: Python
    removes its C++ QCss::AnimationRule by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::AnimationRule is created at the first use, not by
    'QCss::AnimationRule(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::AnimationRule back gives a copy the ritual made
    for Python, in a new cute QCss::AnimationRule.
  """

  #  The classes Qt writes inside QCss::AnimationRule, each a class in here
  #  as in C++.

  class AnimationRuleSet(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCss::AnimationRule::AnimationRuleSet: a plain
    Python object standing in front of one C++
    QCss::AnimationRule::AnimationRuleSet.

    C++ hands a QCss::AnimationRule::AnimationRuleSet around as a copy, so
    every C++ QCss::AnimationRule::AnimationRuleSet behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QCss::AnimationRule::AnimationRuleSet yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QCss::AnimationRule::AnimationRuleSet that Python can read are
    attributes, 3 in all: 'keyFrame', 'declarations', 'timingFunction'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCss::AnimationRule::AnimationRuleSet::~AnimationRuleSet()': the
      destructor: Python removes its C++
      QCss::AnimationRule::AnimationRuleSet by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QCss::AnimationRule::AnimationRuleSet is created at the first
      use, not by 'QCss::AnimationRule::AnimationRuleSet(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCss::AnimationRule::AnimationRuleSet back gives a
      copy the ritual made for Python, in a new cute
      QCss::AnimationRule::AnimationRuleSet.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCss::AnimationRule::AnimationRuleSet'

    #  Qt's '~QCss::AnimationRule::AnimationRuleSet()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QCss::AnimationRule::AnimationRuleSet behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN4QCss13AnimationRule16AnimationRuleSetD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCss::AnimationRule::AnimationRuleSet, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    keyFrame = Field()
    declarations = Field()
    timingFunction = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @keyFrame.GET
    def _getKeyFrame(self) -> float:
      """
      Reads Qt's data member 'float
      QCss::AnimationRule::AnimationRuleSet::keyFrame'.
      """
      #  reads the data member float
      #      QCss::AnimationRule::AnimationRuleSet::keyFrame
      return self.uglySide.call(
          'ritual_get_4QCss13AnimationRule16AnimationRuleSet8keyFrame',
      )

    @declarations.GET
    def _getDeclarations(self) -> QList[QCss.Declaration]:
      """
      Reads Qt's data member 'QList<QCss::Declaration>
      QCss::AnimationRule::AnimationRuleSet::declarations' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QCss::AnimationRule::AnimationRuleSet. It keeps this
      object alive while it is held.
      """
      #  reads the data member QList<Declaration>
      #      QCss::AnimationRule::AnimationRuleSet::declarations
      address = self.uglySide.call(
          'ritual_get_4QCss13AnimationRule16AnimationRuleSet12declarations',
      )
      return QList[QCss.Declaration]._cuteInside(address, self)

    @timingFunction.GET
    def _getTimingFunction(self) -> QCss.Declaration:
      """
      Reads Qt's data member 'QCss::Declaration
      QCss::AnimationRule::AnimationRuleSet::timingFunction' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QCss::AnimationRule::AnimationRuleSet. It keeps this
      object alive while it is held.
      """
      #  reads the data member Declaration
      #      QCss::AnimationRule::AnimationRuleSet::timingFunction
      address = self.uglySide.call(
          'ritual_get_4QCss13AnimationRule16AnimationRuleSet14timingFunctio'
          'n',
      )
      return QCss.Declaration._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @keyFrame.SET
    def _setKeyFrame(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCss::AnimationRule::AnimationRuleSet::keyFrame'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('keyFrame', value, int, float)
      #  writes the data member float
      #      QCss::AnimationRule::AnimationRuleSet::keyFrame
      self.uglySide.call(
          'ritual_set_4QCss13AnimationRule16AnimationRuleSet8keyFrame',
          value,
      )

    @declarations.SET
    def _setDeclarations(self, value: QList[QCss.Declaration]) -> None:
      """
      Writes Qt's data member 'QList<QCss::Declaration>
      QCss::AnimationRule::AnimationRuleSet::declarations'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QCss.Declaration](value)
      if not isinstance(value, QList[QCss.Declaration]):
        raise TypeException('declarations', value, QList[QCss.Declaration])
      #  writes the data member QList<Declaration>
      #      QCss::AnimationRule::AnimationRuleSet::declarations
      self.uglySide.call(
          'ritual_set_4QCss13AnimationRule16AnimationRuleSet12declarations',
          self._valueOf(value),
      )

    @timingFunction.SET
    def _setTimingFunction(self, value: QCss.Declaration) -> None:
      """
      Writes Qt's data member 'QCss::Declaration
      QCss::AnimationRule::AnimationRuleSet::timingFunction'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QCss.Declaration):
        raise TypeException('timingFunction', value, QCss.Declaration)
      #  writes the data member Declaration
      #      QCss::AnimationRule::AnimationRuleSet::timingFunction
      self.uglySide.call(
          'ritual_set_4QCss13AnimationRule16AnimationRuleSet14timingFunctio'
          'n',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AnimationRuleSet:
      """
      Gives a new QCss::AnimationRule::AnimationRuleSet made by Qt's copy
      constructor: a C++ QCss::AnimationRule::AnimationRuleSet of its own,
      which Python owns, holding what this one holds.
      """
      return AnimationRule.AnimationRuleSet(self)

    def __deepcopy__(self, memo: dict) -> AnimationRuleSet:
      """As '__copy__': C++ copies a QCss::AnimationRule::AnimationRuleSet whole."""
      return AnimationRule.AnimationRuleSet(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCss::AnimationRule::AnimationRuleSet::AnimationRuleSet()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcss-animationrule-animationruleset.html
      """
      #  QCss::AnimationRule::AnimationRuleSet::AnimationRuleSet()
      self._noteCreation(
          AnimationRule.AnimationRuleSet, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN4QCss13AnimationRule16AnimationRuleSetC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: AnimationRule.AnimationRuleSet) -> None:
      """
      Notes what was given, for Qt's
      'QCss::AnimationRule::AnimationRuleSet::AnimationRuleSet(const
      QCss::AnimationRule::AnimationRuleSet &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcss-animationrule-animationruleset.html

      Parameters
      ----------

      other : AnimationRule.AnimationRuleSet
        Passed on as a value: Qt reads the C++
        QCss::AnimationRule::AnimationRuleSet, which stays Python's own.
      """
      #  QCss::AnimationRule::AnimationRuleSet::AnimationRuleSet(const
      #      QCss::AnimationRule::AnimationRuleSet &other)
      self._noteCreation(
          AnimationRule.AnimationRuleSet, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN4QCss13AnimationRule16AnimationRuleSetC1ERKS1_',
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

  #  Qt's 'QList<QCss::AnimationRule::AnimationRuleSet>': the list of
  #  QCss::AnimationRule::AnimationRuleSet, which 'QList[AnimationRuleSet]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QCss::AnimationRule::AnimationRuleSet.
  QList.createSpecialization(
      AnimationRuleSet, 'value',
      make='ritual_list_make_QCss__AnimationRule__AnimationRuleSet',
      add='ritual_list_add_QCss__AnimationRule__AnimationRuleSet',
      size='ritual_list_size_QCss__AnimationRule__AnimationRuleSet',
      at='ritual_list_at_QCss__AnimationRule__AnimationRuleSet',
      drop='ritual_list_drop_QCss__AnimationRule__AnimationRuleSet',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::AnimationRule'

  #  Qt's '~QCss::AnimationRule()'. Naming it makes this a value class:
  #  Python owns every C++ QCss::AnimationRule behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QCss13AnimationRuleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::AnimationRule, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  animName = Field()
  ruleSets = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @animName.GET
  def _getAnimName(self) -> str:
    """
    Reads Qt's data member 'QString QCss::AnimationRule::animName'.
    """
    #  reads the data member QString QCss::AnimationRule::animName
    return self.uglySide.call('ritual_get_4QCss13AnimationRule8animName')

  @ruleSets.GET
  def _getRuleSets(self) -> QList[AnimationRuleSet]:
    """
    Reads Qt's data member 'QList<QCss::AnimationRule::AnimationRuleSet>
    QCss::AnimationRule::ruleSets' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QCss::AnimationRule. It keeps this object alive while it is held.
    """
    #  reads the data member QList<AnimationRuleSet>
    #      QCss::AnimationRule::ruleSets
    address = self.uglySide.call('ritual_get_4QCss13AnimationRule8ruleSets')
    return QList[QCss.AnimationRule.AnimationRuleSet]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @animName.SET
  def _setAnimName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCss::AnimationRule::animName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('animName', value, str)
    #  writes the data member QString QCss::AnimationRule::animName
    self.uglySide.call('ritual_set_4QCss13AnimationRule8animName', value)

  @ruleSets.SET
  def _setRuleSets(self, value: QList[AnimationRuleSet]) -> None:
    """
    Writes Qt's data member 'QList<QCss::AnimationRule::AnimationRuleSet>
    QCss::AnimationRule::ruleSets'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.AnimationRule.AnimationRuleSet](value)
    if not isinstance(value, QList[QCss.AnimationRule.AnimationRuleSet]):
      raise TypeException(
          'ruleSets', value, QList[QCss.AnimationRule.AnimationRuleSet])
    #  writes the data member QList<AnimationRuleSet>
    #      QCss::AnimationRule::ruleSets
    self.uglySide.call(
        'ritual_set_4QCss13AnimationRule8ruleSets', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AnimationRule:
    """
    Gives a new QCss::AnimationRule made by Qt's copy constructor: a C++
    QCss::AnimationRule of its own, which Python owns, holding what this one
    holds.
    """
    return AnimationRule(self)

  def __deepcopy__(self, memo: dict) -> AnimationRule:
    """As '__copy__': C++ copies a QCss::AnimationRule whole."""
    return AnimationRule(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::AnimationRule::AnimationRule()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-animationrule.html#AnimationRule
    """
    #  QCss::AnimationRule::AnimationRule()
    self._noteCreation(AnimationRule, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss13AnimationRuleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AnimationRule) -> None:
    """
    Notes what was given, for Qt's 'QCss::AnimationRule::AnimationRule(const
    QCss::AnimationRule &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-animationrule.html#AnimationRule

    Parameters
    ----------

    other : AnimationRule
      Passed on as a value: Qt reads the C++ QCss::AnimationRule, which stays
      Python's own.
    """
    #  QCss::AnimationRule::AnimationRule(const QCss::AnimationRule &other)
    self._noteCreation(AnimationRule, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss13AnimationRuleC1ERKS0_',
        self._valueOf(other),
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


#  Qt's 'QList<QCss::AnimationRule>': the list of QCss::AnimationRule, which
#  'QList[AnimationRule]' gives. It is made here, so that there is one as
#  soon as there can be a QCss::AnimationRule.
QList.createSpecialization(
    AnimationRule, 'value',
    make='ritual_list_make_QCss__AnimationRule',
    add='ritual_list_add_QCss__AnimationRule',
    size='ritual_list_size_QCss__AnimationRule',
    at='ritual_list_at_QCss__AnimationRule',
    drop='ritual_list_drop_QCss__AnimationRule',
)
