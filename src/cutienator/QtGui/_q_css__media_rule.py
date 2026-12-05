"""
QCss::MediaRule binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::MediaRule to be private: it declares the class in a header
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
from ..QtCore import QList, QStringList


class MediaRule(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::MediaRule: a plain Python object standing in
  front of one C++ QCss::MediaRule.

  C++ hands a QCss::MediaRule around as a copy, so every C++ QCss::MediaRule
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCss::MediaRule yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCss::MediaRule that Python
  can read are attributes, 2 in all: 'media', 'styleRules'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::MediaRule::~MediaRule()': the destructor: Python removes its
    C++ QCss::MediaRule by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::MediaRule is created at the first use, not by
    'QCss::MediaRule(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::MediaRule back gives a copy the ritual made for
    Python, in a new cute QCss::MediaRule.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::MediaRule'

  #  Qt's '~QCss::MediaRule()'. Naming it makes this a value class: Python
  #  owns every C++ QCss::MediaRule behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN4QCss9MediaRuleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::MediaRule, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  media = Field()
  styleRules = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @media.GET
  def _getMedia(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QCss::MediaRule::media' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCss::MediaRule. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList QCss::MediaRule::media
    address = self.uglySide.call('ritual_get_4QCss9MediaRule5media')
    return QStringList._cuteInside(address, self)

  @styleRules.GET
  def _getStyleRules(self) -> QList[QCss.StyleRule]:
    """
    Reads Qt's data member 'QList<QCss::StyleRule>
    QCss::MediaRule::styleRules' in place: what it gives stands for the
    member itself, and a change made through it changes this QCss::MediaRule.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<StyleRule> QCss::MediaRule::styleRules
    address = self.uglySide.call('ritual_get_4QCss9MediaRule10styleRules')
    return QList[QCss.StyleRule]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @media.SET
  def _setMedia(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QCss::MediaRule::media'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('media', value, QStringList)
    #  writes the data member QStringList QCss::MediaRule::media
    self.uglySide.call(
        'ritual_set_4QCss9MediaRule5media', self._valueOf(value),
    )

  @styleRules.SET
  def _setStyleRules(self, value: QList[QCss.StyleRule]) -> None:
    """
    Writes Qt's data member 'QList<QCss::StyleRule>
    QCss::MediaRule::styleRules'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.StyleRule](value)
    if not isinstance(value, QList[QCss.StyleRule]):
      raise TypeException('styleRules', value, QList[QCss.StyleRule])
    #  writes the data member QList<StyleRule> QCss::MediaRule::styleRules
    self.uglySide.call(
        'ritual_set_4QCss9MediaRule10styleRules', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MediaRule:
    """
    Gives a new QCss::MediaRule made by Qt's copy constructor: a C++
    QCss::MediaRule of its own, which Python owns, holding what this one
    holds.
    """
    return MediaRule(self)

  def __deepcopy__(self, memo: dict) -> MediaRule:
    """As '__copy__': C++ copies a QCss::MediaRule whole."""
    return MediaRule(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::MediaRule::MediaRule()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-mediarule.html#MediaRule
    """
    #  QCss::MediaRule::MediaRule()
    self._noteCreation(MediaRule, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss9MediaRuleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: MediaRule) -> None:
    """
    Notes what was given, for Qt's 'QCss::MediaRule::MediaRule(const
    QCss::MediaRule &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-mediarule.html#MediaRule

    Parameters
    ----------

    other : MediaRule
      Passed on as a value: Qt reads the C++ QCss::MediaRule, which stays
      Python's own.
    """
    #  QCss::MediaRule::MediaRule(const QCss::MediaRule &other)
    self._noteCreation(MediaRule, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss9MediaRuleC1ERKS0_', self._valueOf(other),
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


#  Qt's 'QList<QCss::MediaRule>': the list of QCss::MediaRule, which
#  'QList[MediaRule]' gives. It is made here, so that there is one as soon as
#  there can be a QCss::MediaRule.
QList.createSpecialization(
    MediaRule, 'value',
    make='ritual_list_make_QCss__MediaRule',
    add='ritual_list_add_QCss__MediaRule',
    size='ritual_list_size_QCss__MediaRule',
    at='ritual_list_at_QCss__MediaRule',
    drop='ritual_list_drop_QCss__MediaRule',
)
