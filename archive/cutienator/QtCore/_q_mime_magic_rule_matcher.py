"""
QMimeMagicRuleMatcher binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qmimemagicrulematcher_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QMimeMagicRuleMatcher to be private: it declares the class in a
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
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QByteArray, QMimeMagicRule
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QMimeMagicRule = WAIT['QMimeMagicRule']


class QMimeMagicRuleMatcher(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMimeMagicRuleMatcher: a plain Python object standing
  in front of one C++ QMimeMagicRuleMatcher.

  C++ hands a QMimeMagicRuleMatcher around as a copy, so every C++
  QMimeMagicRuleMatcher behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMimeMagicRuleMatcher that has a ritual and that
  Python can call so far, 8 names in all: 'swap', '__eq__', 'addRule',
  'addRules', 'magicRules', 'matches', 'priority', 'mimetype'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QMimeMagicRuleMatcher that Python can read are attributes, 3 in all:
  'm_list', 'm_priority', 'm_mimetype'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMimeMagicRuleMatcher::~QMimeMagicRuleMatcher()': the destructor:
    Python removes its C++ QMimeMagicRuleMatcher by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QMimeMagicRuleMatcher is created at the first use, not by
    'QMimeMagicRuleMatcher(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMimeMagicRuleMatcher back gives a copy the ritual
    made for Python, in a new cute QMimeMagicRuleMatcher.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMimeMagicRuleMatcher'

  #  Qt's '~QMimeMagicRuleMatcher()'. Naming it makes this a value class:
  #  Python owns every C++ QMimeMagicRuleMatcher behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QMimeMagicRuleMatcherD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMimeMagicRuleMatcher, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_list = Field()
  m_priority = Field()
  m_mimetype = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_list.GET
  def _getM_list(self) -> QList[QMimeMagicRule]:
    """
    Reads Qt's data member 'QList<QMimeMagicRule>
    QMimeMagicRuleMatcher::m_list' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QMimeMagicRuleMatcher. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QMimeMagicRule>
    #      QMimeMagicRuleMatcher::m_list
    address = self.uglySide.call('ritual_get_21QMimeMagicRuleMatcher6m_list')
    from . import QMimeMagicRule
    return QList[QMimeMagicRule]._cuteInside(address, self)

  @m_priority.GET
  def _getM_priority(self) -> int:
    """
    Reads Qt's data member 'unsigned int QMimeMagicRuleMatcher::m_priority'.
    """
    #  reads the data member unsigned int QMimeMagicRuleMatcher::m_priority
    return self.uglySide.call(
        'ritual_get_21QMimeMagicRuleMatcher10m_priority',
    )

  @m_mimetype.GET
  def _getM_mimetype(self) -> str:
    """
    Reads Qt's data member 'QString QMimeMagicRuleMatcher::m_mimetype'.
    """
    #  reads the data member QString QMimeMagicRuleMatcher::m_mimetype
    return self.uglySide.call(
        'ritual_get_21QMimeMagicRuleMatcher10m_mimetype',
    )

  def magicRules(self) -> QList[QMimeMagicRule]:
    """
    Calls Qt's 'QList<QMimeMagicRule> QMimeMagicRuleMatcher::magicRules()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimemagicrulematcher.html#magicRules

    Returns
    -------

    QList[QMimeMagicRule]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QMimeMagicRule> QMimeMagicRuleMatcher::magicRules() const
    address = self.uglySide.call(
        'ritual_ZNK21QMimeMagicRuleMatcher10magicRulesEv',
    )
    from . import QMimeMagicRule
    return QList[QMimeMagicRule]._cuteOwning(address)

  @overload(QByteArray)
  def matches(self, data: QByteArray) -> bool:
    """
    Calls Qt's 'bool QMimeMagicRuleMatcher::matches(const QByteArray &data)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrulematcher.html#matches

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QMimeMagicRuleMatcher::matches(const QByteArray &data) const
    return self.uglySide.call(
        'ritual_ZNK21QMimeMagicRuleMatcher7matchesERK10QByteArray',
        self._valueOf(data),
    )

  def priority(self) -> int:
    """
    Calls Qt's 'unsigned int QMimeMagicRuleMatcher::priority() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimemagicrulematcher.html#priority
    """
    #  unsigned int QMimeMagicRuleMatcher::priority() const
    return self.uglySide.call('ritual_ZNK21QMimeMagicRuleMatcher8priorityEv')

  def mimetype(self) -> str:
    """
    Calls Qt's 'QString QMimeMagicRuleMatcher::mimetype() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimemagicrulematcher.html#mimetype

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMimeMagicRuleMatcher::mimetype() const
    return self.uglySide.call('ritual_ZNK21QMimeMagicRuleMatcher8mimetypeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_list.SET
  def _setM_list(self, value: QList[QMimeMagicRule]) -> None:
    """
    Writes Qt's data member 'QList<QMimeMagicRule>
    QMimeMagicRuleMatcher::m_list'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QMimeMagicRule
    if isinstance(value, (list, tuple)):
      value = QList[QMimeMagicRule](value)
    if not isinstance(value, QList[QMimeMagicRule]):
      raise TypeException('m_list', value, QList[QMimeMagicRule])
    #  writes the data member QList<QMimeMagicRule>
    #      QMimeMagicRuleMatcher::m_list
    self.uglySide.call(
        'ritual_set_21QMimeMagicRuleMatcher6m_list', self._valueOf(value),
    )

  @m_priority.SET
  def _setM_priority(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int QMimeMagicRuleMatcher::m_priority'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_priority', value, int)
    #  writes the data member unsigned int QMimeMagicRuleMatcher::m_priority
    self.uglySide.call(
        'ritual_set_21QMimeMagicRuleMatcher10m_priority', value,
    )

  @m_mimetype.SET
  def _setM_mimetype(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMimeMagicRuleMatcher::m_mimetype'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_mimetype', value, str)
    #  writes the data member QString QMimeMagicRuleMatcher::m_mimetype
    self.uglySide.call(
        'ritual_set_21QMimeMagicRuleMatcher10m_mimetype', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMimeMagicRuleMatcher:
    """
    Gives a new QMimeMagicRuleMatcher made by Qt's copy constructor: a C++
    QMimeMagicRuleMatcher of its own, which Python owns, holding what this
    one holds.
    """
    return QMimeMagicRuleMatcher(self)

  def __deepcopy__(self, memo: dict) -> QMimeMagicRuleMatcher:
    """As '__copy__': C++ copies a QMimeMagicRuleMatcher whole."""
    return QMimeMagicRuleMatcher(self)

  @overload(THIS)
  def __eq__(self, other: QMimeMagicRuleMatcher) -> bool:
    """
    Calls Qt's 'bool QMimeMagicRuleMatcher::operator==(const
    QMimeMagicRuleMatcher &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimemagicrulematcher.html#operator==

    Parameters
    ----------

    other : QMimeMagicRuleMatcher
      Passed on as a value: Qt reads the C++ QMimeMagicRuleMatcher, which
      stays Python's own.
    """
    #  bool QMimeMagicRuleMatcher::operator==(const QMimeMagicRuleMatcher
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK21QMimeMagicRuleMatchereqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  @overload(str, int)
  def __init__(self, mime: str, priority: int = 65535) -> None:
    """
    Notes what was given, for Qt's
    'QMimeMagicRuleMatcher::QMimeMagicRuleMatcher(const QString &mime,
    unsigned int priority)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimemagicrulematcher.html#QMimeMagicRuleMatcher

    Parameters
    ----------

    mime : str
      Passed on as it is: a QString is made of it for the call.

    priority : int
      Passed on as it is. May be left out, as in Qt: it is then 65535.
    """
    #  QMimeMagicRuleMatcher::QMimeMagicRuleMatcher(const QString &mime,
    #      unsigned int priority)
    self._noteCreation(QMimeMagicRuleMatcher, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QMimeMagicRuleMatcherC1ERK7QStringj',
        mime, priority,
    ))

  @overload(THIS)
  def __init__(self, other: QMimeMagicRuleMatcher) -> None:
    """
    Notes what was given, for Qt's
    'QMimeMagicRuleMatcher::QMimeMagicRuleMatcher(const QMimeMagicRuleMatcher
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimemagicrulematcher.html#QMimeMagicRuleMatcher

    Parameters
    ----------

    other : QMimeMagicRuleMatcher
      Passed on as a value: Qt reads the C++ QMimeMagicRuleMatcher, which
      stays Python's own.
    """
    #  QMimeMagicRuleMatcher::QMimeMagicRuleMatcher(const
    #      QMimeMagicRuleMatcher &other)
    self._noteCreation(QMimeMagicRuleMatcher, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QMimeMagicRuleMatcherC1ERKS_',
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

  @overload(THIS)
  def swap(self, other: QMimeMagicRuleMatcher) -> None:
    """
    Calls Qt's 'void QMimeMagicRuleMatcher::swap(QMimeMagicRuleMatcher
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrulematcher.html#swap

    Parameters
    ----------

    other : QMimeMagicRuleMatcher
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QMimeMagicRuleMatcher::swap(QMimeMagicRuleMatcher &other)
    self.uglySide.call(
        'ritual_ZN21QMimeMagicRuleMatcher4swapERS_', self._addressOf(other),
    )

  @overload(QMimeMagicRule)
  def addRule(self, rule: QMimeMagicRule) -> None:
    """
    Calls Qt's 'void QMimeMagicRuleMatcher::addRule(const QMimeMagicRule
    &rule)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrulematcher.html#addRule

    Parameters
    ----------

    rule : QMimeMagicRule
      Passed on as a value: Qt reads the C++ QMimeMagicRule, which stays
      Python's own.
    """
    #  void QMimeMagicRuleMatcher::addRule(const QMimeMagicRule &rule)
    self.uglySide.call(
        'ritual_ZN21QMimeMagicRuleMatcher7addRuleERK14QMimeMagicRule',
        self._valueOf(rule),
    )

  @overload(QList[QMimeMagicRule])
  def addRules(self, rules: QList[QMimeMagicRule]) -> None:
    """
    Calls Qt's 'void QMimeMagicRuleMatcher::addRules(const
    QList<QMimeMagicRule> &rules)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimemagicrulematcher.html#addRules

    Parameters
    ----------

    rules : QList[QMimeMagicRule]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QMimeMagicRuleMatcher::addRules(const QList<QMimeMagicRule>
    #      &rules)
    self.uglySide.call(
        'ritual_ZN21QMimeMagicRuleMatcher8addRulesERK5QListI14QMimeMagicRul'
        'eE',
        self._valueOf(rules),
    )


#  Qt's 'QList<QMimeMagicRuleMatcher>': the list of QMimeMagicRuleMatcher,
#  which 'QList[QMimeMagicRuleMatcher]' gives. It is made here, so that there
#  is one as soon as there can be a QMimeMagicRuleMatcher.
QList.createSpecialization(
    QMimeMagicRuleMatcher, 'value',
    make='ritual_list_make_QMimeMagicRuleMatcher',
    add='ritual_list_add_QMimeMagicRuleMatcher',
    size='ritual_list_size_QMimeMagicRuleMatcher',
    at='ritual_list_at_QMimeMagicRuleMatcher',
    drop='ritual_list_drop_QMimeMagicRuleMatcher',
)
