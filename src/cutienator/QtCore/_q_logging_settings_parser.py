"""
QLoggingSettingsParser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qloggingregistry_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QLoggingSettingsParser to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QLoggingRule

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLoggingSettingsParser(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLoggingSettingsParser: a plain Python object
  standing in front of one C++ QLoggingSettingsParser.

  C++ hands a QLoggingSettingsParser around as a copy, so every C++
  QLoggingSettingsParser behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLoggingSettingsParser that has a ritual and that
  Python can call so far, 4 names in all: 'setImplicitRulesSection',
  'setContent', 'rules', 'parseNextLine'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QLoggingSettingsParser that
  Python can read are attributes, 2 in all: 'm_inRulesSection', '_rules'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLoggingSettingsParser::~QLoggingSettingsParser()': the destructor:
    Python removes its C++ QLoggingSettingsParser by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QLoggingSettingsParser is created at the first use, not by
    'QLoggingSettingsParser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLoggingSettingsParser back gives a copy the ritual
    made for Python, in a new cute QLoggingSettingsParser.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLoggingSettingsParser'

  #  Qt's '~QLoggingSettingsParser()'. Naming it makes this a value class:
  #  Python owns every C++ QLoggingSettingsParser behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QLoggingSettingsParserD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLoggingSettingsParser, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_inRulesSection = Field()
  _rules = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inRulesSection.GET
  def _getM_inRulesSection(self) -> bool:
    """
    Reads Qt's data member 'bool QLoggingSettingsParser::m_inRulesSection'.
    """
    #  reads the data member bool QLoggingSettingsParser::m_inRulesSection
    return self.uglySide.call(
        'ritual_get_22QLoggingSettingsParser16m_inRulesSection',
    )

  @_rules.GET
  def _getRules(self) -> QList[QLoggingRule]:
    """
    Reads Qt's data member 'QList<QLoggingRule>
    QLoggingSettingsParser::_rules' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QLoggingSettingsParser. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QLoggingRule>
    #      QLoggingSettingsParser::_rules
    address = self.uglySide.call(
        'ritual_get_22QLoggingSettingsParser6_rules',
    )
    from . import QLoggingRule
    return QList[QLoggingRule]._cuteInside(address, self)

  def rules(self) -> QList[QLoggingRule]:
    """
    Calls Qt's 'QList<QLoggingRule> QLoggingSettingsParser::rules() const'.

    Qt's own words: https://doc.qt.io/qt-6/qloggingsettingsparser.html#rules

    Returns
    -------

    QList[QLoggingRule]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QLoggingRule> QLoggingSettingsParser::rules() const
    address = self.uglySide.call(
        'ritual_ZNK22QLoggingSettingsParser5rulesEv',
    )
    from . import QLoggingRule
    return QList[QLoggingRule]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inRulesSection.SET
  def _setM_inRulesSection(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLoggingSettingsParser::m_inRulesSection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_inRulesSection', value, bool)
    #  writes the data member bool QLoggingSettingsParser::m_inRulesSection
    self.uglySide.call(
        'ritual_set_22QLoggingSettingsParser16m_inRulesSection', value,
    )

  @_rules.SET
  def _setRules(self, value: QList[QLoggingRule]) -> None:
    """
    Writes Qt's data member 'QList<QLoggingRule>
    QLoggingSettingsParser::_rules'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QLoggingRule
    if isinstance(value, (list, tuple)):
      value = QList[QLoggingRule](value)
    if not isinstance(value, QList[QLoggingRule]):
      raise TypeException('_rules', value, QList[QLoggingRule])
    #  writes the data member QList<QLoggingRule>
    #      QLoggingSettingsParser::_rules
    self.uglySide.call(
        'ritual_set_22QLoggingSettingsParser6_rules', self._valueOf(value),
    )

  @overload(bool)
  def setImplicitRulesSection(self, inRulesSection: bool) -> None:
    """
    Calls Qt's 'void QLoggingSettingsParser::setImplicitRulesSection(bool
    inRulesSection)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingsettingsparser.html

    Parameters
    ----------

    inRulesSection : bool
      Passed on as it is.
    """
    #  void QLoggingSettingsParser::setImplicitRulesSection(bool
    #      inRulesSection)
    self.uglySide.call(
        'ritual_ZN22QLoggingSettingsParser23setImplicitRulesSectionEb',
        inRulesSection,
    )

  @overload(str, int)
  def setContent(self, content: str, separator: int) -> None:
    """
    Calls Qt's 'void QLoggingSettingsParser::setContent(QStringView content,
    char16_t separator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingsettingsparser.html#setContent

    Parameters
    ----------

    content : str
      Passed on as it is: a QString is made of it for the call.

    separator : int
      Passed on as it is.
    """
    #  void QLoggingSettingsParser::setContent(QStringView content, char16_t
    #      separator)
    self.uglySide.call(
        'ritual_ZN22QLoggingSettingsParser10setContentE11QStringViewDs',
        content, separator,
    )

  @overload(int)
  @overload(NoneType)
  def setContent(self, stream: Optional[int]) -> None:
    """
    Calls Qt's 'void QLoggingSettingsParser::setContent(FILE *stream)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingsettingsparser.html#setContent

    Parameters
    ----------

    stream : Optional[int]
      The address of a 'FILE', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QLoggingSettingsParser::setContent(FILE *stream)
    self.uglySide.call(
        'ritual_ZN22QLoggingSettingsParser10setContentEP8_IO_FILE', stream,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLoggingSettingsParser:
    """
    Gives a new QLoggingSettingsParser made by Qt's copy constructor: a C++
    QLoggingSettingsParser of its own, which Python owns, holding what this
    one holds.
    """
    return QLoggingSettingsParser(self)

  def __deepcopy__(self, memo: dict) -> QLoggingSettingsParser:
    """As '__copy__': C++ copies a QLoggingSettingsParser whole."""
    return QLoggingSettingsParser(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QLoggingSettingsParser::QLoggingSettingsParser()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingsettingsparser.html#QLoggingSettingsParser
    """
    #  QLoggingSettingsParser::QLoggingSettingsParser()
    self._noteCreation(QLoggingSettingsParser, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QLoggingSettingsParserC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLoggingSettingsParser) -> None:
    """
    Notes what was given, for Qt's
    'QLoggingSettingsParser::QLoggingSettingsParser(const
    QLoggingSettingsParser &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingsettingsparser.html#QLoggingSettingsParser

    Parameters
    ----------

    other : QLoggingSettingsParser
      Passed on as a value: Qt reads the C++ QLoggingSettingsParser, which
      stays Python's own.
    """
    #  QLoggingSettingsParser::QLoggingSettingsParser(const
    #      QLoggingSettingsParser &other)
    self._noteCreation(QLoggingSettingsParser, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QLoggingSettingsParserC1ERKS_',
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

  @overload(str)
  def parseNextLine(self, line: str) -> None:
    """
    Calls Qt's 'void QLoggingSettingsParser::parseNextLine(QStringView
    line)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingsettingsparser.html#parseNextLine

    Parameters
    ----------

    line : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QLoggingSettingsParser::parseNextLine(QStringView line)
    self.uglySide.call(
        'ritual_ZN22QLoggingSettingsParser13parseNextLineE11QStringView',
        line,
    )
