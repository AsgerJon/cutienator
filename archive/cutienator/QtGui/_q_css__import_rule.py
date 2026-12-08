"""
QCss::ImportRule binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::ImportRule to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList, QStringList


class ImportRule(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::ImportRule: a plain Python object standing in
  front of one C++ QCss::ImportRule.

  C++ hands a QCss::ImportRule around as a copy, so every C++
  QCss::ImportRule behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCss::ImportRule yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCss::ImportRule that Python
  can read are attributes, 2 in all: 'href', 'media'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::ImportRule::~ImportRule()': the destructor: Python removes
    its C++ QCss::ImportRule by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::ImportRule is created at the first use, not by
    'QCss::ImportRule(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::ImportRule back gives a copy the ritual made
    for Python, in a new cute QCss::ImportRule.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::ImportRule'

  #  Qt's '~QCss::ImportRule()'. Naming it makes this a value class: Python
  #  owns every C++ QCss::ImportRule behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN4QCss10ImportRuleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::ImportRule, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  href = Field()
  media = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @href.GET
  def _getHref(self) -> str:
    """
    Reads Qt's data member 'QString QCss::ImportRule::href'.
    """
    #  reads the data member QString QCss::ImportRule::href
    return self.uglySide.call('ritual_get_4QCss10ImportRule4href')

  @media.GET
  def _getMedia(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QCss::ImportRule::media' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCss::ImportRule. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList QCss::ImportRule::media
    address = self.uglySide.call('ritual_get_4QCss10ImportRule5media')
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @href.SET
  def _setHref(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCss::ImportRule::href'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('href', value, str)
    #  writes the data member QString QCss::ImportRule::href
    self.uglySide.call('ritual_set_4QCss10ImportRule4href', value)

  @media.SET
  def _setMedia(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QCss::ImportRule::media'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('media', value, QStringList)
    #  writes the data member QStringList QCss::ImportRule::media
    self.uglySide.call(
        'ritual_set_4QCss10ImportRule5media', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ImportRule:
    """
    Gives a new QCss::ImportRule made by Qt's copy constructor: a C++
    QCss::ImportRule of its own, which Python owns, holding what this one
    holds.
    """
    return ImportRule(self)

  def __deepcopy__(self, memo: dict) -> ImportRule:
    """As '__copy__': C++ copies a QCss::ImportRule whole."""
    return ImportRule(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::ImportRule::ImportRule()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-importrule.html#ImportRule
    """
    #  QCss::ImportRule::ImportRule()
    self._noteCreation(ImportRule, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss10ImportRuleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ImportRule) -> None:
    """
    Notes what was given, for Qt's 'QCss::ImportRule::ImportRule(const
    QCss::ImportRule &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-importrule.html#ImportRule

    Parameters
    ----------

    other : ImportRule
      Passed on as a value: Qt reads the C++ QCss::ImportRule, which stays
      Python's own.
    """
    #  QCss::ImportRule::ImportRule(const QCss::ImportRule &other)
    self._noteCreation(ImportRule, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss10ImportRuleC1ERKS0_', self._valueOf(other),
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


#  Qt's 'QList<QCss::ImportRule>': the list of QCss::ImportRule, which
#  'QList[ImportRule]' gives. It is made here, so that there is one as soon
#  as there can be a QCss::ImportRule.
QList.createSpecialization(
    ImportRule, 'value',
    make='ritual_list_make_QCss__ImportRule',
    add='ritual_list_add_QCss__ImportRule',
    size='ritual_list_size_QCss__ImportRule',
    at='ritual_list_at_QCss__ImportRule',
    drop='ritual_list_drop_QCss__ImportRule',
)
