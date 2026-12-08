"""
QCss::BasicSelector binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::BasicSelector to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList


class BasicSelector(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::BasicSelector: a plain Python object standing
  in front of one C++ QCss::BasicSelector.

  C++ hands a QCss::BasicSelector around as a copy, so every C++
  QCss::BasicSelector behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCss::BasicSelector yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QCss::BasicSelector that
  Python can read are attributes, 5 in all: 'elementName', 'ids', 'pseudos',
  'attributeSelectors', 'relationToNext'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::BasicSelector::~BasicSelector()': the destructor: Python
    removes its C++ QCss::BasicSelector by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::BasicSelector is created at the first use, not by
    'QCss::BasicSelector(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::BasicSelector back gives a copy the ritual made
    for Python, in a new cute QCss::BasicSelector.
  """

  #  The enums Qt writes inside QCss::BasicSelector, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Relation(CuteNum):
    """
    The enum 'QCss::BasicSelector::Relation' of Qt, with the 5 names Qt gives
    in it.
    """

    NoRelation = Kee[int](0)
    MatchNextSelectorIfAncestor = Kee[int](1)
    MatchNextSelectorIfParent = Kee[int](2)
    MatchNextSelectorIfDirectAdjecent = Kee[int](3)
    MatchNextSelectorIfIndirectAdjecent = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::BasicSelector'

  #  Qt's '~QCss::BasicSelector()'. Naming it makes this a value class:
  #  Python owns every C++ QCss::BasicSelector behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QCss13BasicSelectorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::BasicSelector, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  elementName = Field()
  ids = Field()
  pseudos = Field()
  attributeSelectors = Field()
  relationToNext = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @elementName.GET
  def _getElementName(self) -> str:
    """
    Reads Qt's data member 'QString QCss::BasicSelector::elementName'.
    """
    #  reads the data member QString QCss::BasicSelector::elementName
    return self.uglySide.call('ritual_get_4QCss13BasicSelector11elementName')

  @ids.GET
  def _getIds(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QCss::BasicSelector::ids' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCss::BasicSelector. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList QCss::BasicSelector::ids
    address = self.uglySide.call('ritual_get_4QCss13BasicSelector3ids')
    return QStringList._cuteInside(address, self)

  @pseudos.GET
  def _getPseudos(self) -> QList[QCss.Pseudo]:
    """
    Reads Qt's data member 'QList<QCss::Pseudo> QCss::BasicSelector::pseudos'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QCss::BasicSelector. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<Pseudo> QCss::BasicSelector::pseudos
    address = self.uglySide.call('ritual_get_4QCss13BasicSelector7pseudos')
    return QList[QCss.Pseudo]._cuteInside(address, self)

  @attributeSelectors.GET
  def _getAttributeSelectors(self) -> QList[QCss.AttributeSelector]:
    """
    Reads Qt's data member 'QList<QCss::AttributeSelector>
    QCss::BasicSelector::attributeSelectors' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QCss::BasicSelector. It keeps this object alive while it is held.
    """
    #  reads the data member QList<AttributeSelector>
    #      QCss::BasicSelector::attributeSelectors
    address = self.uglySide.call(
        'ritual_get_4QCss13BasicSelector18attributeSelectors',
    )
    return QList[QCss.AttributeSelector]._cuteInside(address, self)

  @relationToNext.GET
  def _getRelationToNext(self) -> Relation:
    """
    Reads Qt's data member 'QCss::BasicSelector::Relation
    QCss::BasicSelector::relationToNext'.
    """
    #  reads the data member Relation QCss::BasicSelector::relationToNext
    return BasicSelector.Relation(self.uglySide.call(
        'ritual_get_4QCss13BasicSelector14relationToNext',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @elementName.SET
  def _setElementName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCss::BasicSelector::elementName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('elementName', value, str)
    #  writes the data member QString QCss::BasicSelector::elementName
    self.uglySide.call('ritual_set_4QCss13BasicSelector11elementName', value)

  @ids.SET
  def _setIds(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QCss::BasicSelector::ids'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('ids', value, QStringList)
    #  writes the data member QStringList QCss::BasicSelector::ids
    self.uglySide.call(
        'ritual_set_4QCss13BasicSelector3ids', self._valueOf(value),
    )

  @pseudos.SET
  def _setPseudos(self, value: QList[QCss.Pseudo]) -> None:
    """
    Writes Qt's data member 'QList<QCss::Pseudo>
    QCss::BasicSelector::pseudos'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.Pseudo](value)
    if not isinstance(value, QList[QCss.Pseudo]):
      raise TypeException('pseudos', value, QList[QCss.Pseudo])
    #  writes the data member QList<Pseudo> QCss::BasicSelector::pseudos
    self.uglySide.call(
        'ritual_set_4QCss13BasicSelector7pseudos', self._valueOf(value),
    )

  @attributeSelectors.SET
  def _setAttributeSelectors(
      self,
      value: QList[QCss.AttributeSelector],
  ) -> None:
    """
    Writes Qt's data member 'QList<QCss::AttributeSelector>
    QCss::BasicSelector::attributeSelectors'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.AttributeSelector](value)
    if not isinstance(value, QList[QCss.AttributeSelector]):
      raise TypeException(
          'attributeSelectors', value, QList[QCss.AttributeSelector])
    #  writes the data member QList<AttributeSelector>
    #      QCss::BasicSelector::attributeSelectors
    self.uglySide.call(
        'ritual_set_4QCss13BasicSelector18attributeSelectors',
        self._valueOf(value),
    )

  @relationToNext.SET
  def _setRelationToNext(self, value: Relation) -> None:
    """
    Writes Qt's data member 'QCss::BasicSelector::Relation
    QCss::BasicSelector::relationToNext'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, BasicSelector.Relation):
      raise TypeException('relationToNext', value, BasicSelector.Relation)
    #  writes the data member Relation QCss::BasicSelector::relationToNext
    self.uglySide.call(
        'ritual_set_4QCss13BasicSelector14relationToNext', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BasicSelector:
    """
    Gives a new QCss::BasicSelector made by Qt's copy constructor: a C++
    QCss::BasicSelector of its own, which Python owns, holding what this one
    holds.
    """
    return BasicSelector(self)

  def __deepcopy__(self, memo: dict) -> BasicSelector:
    """As '__copy__': C++ copies a QCss::BasicSelector whole."""
    return BasicSelector(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::BasicSelector::BasicSelector()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-basicselector.html#BasicSelector
    """
    #  QCss::BasicSelector::BasicSelector()
    self._noteCreation(BasicSelector, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss13BasicSelectorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BasicSelector) -> None:
    """
    Notes what was given, for Qt's 'QCss::BasicSelector::BasicSelector(const
    QCss::BasicSelector &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-basicselector.html#BasicSelector

    Parameters
    ----------

    other : BasicSelector
      Passed on as a value: Qt reads the C++ QCss::BasicSelector, which stays
      Python's own.
    """
    #  QCss::BasicSelector::BasicSelector(const QCss::BasicSelector &other)
    self._noteCreation(BasicSelector, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss13BasicSelectorC1ERKS0_',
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


#  Qt's 'QList<QCss::BasicSelector>': the list of QCss::BasicSelector, which
#  'QList[BasicSelector]' gives. It is made here, so that there is one as
#  soon as there can be a QCss::BasicSelector.
QList.createSpecialization(
    BasicSelector, 'value',
    make='ritual_list_make_QCss__BasicSelector',
    add='ritual_list_add_QCss__BasicSelector',
    size='ritual_list_size_QCss__BasicSelector',
    at='ritual_list_at_QCss__BasicSelector',
    drop='ritual_list_drop_QCss__BasicSelector',
)
