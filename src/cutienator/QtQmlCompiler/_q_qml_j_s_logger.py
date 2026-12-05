"""
QQmlJSLogger binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljslogger_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlJSLogger to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet
from ..QtQml import QQmlJS
from . import QQmlSA, QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import Message, QQmlJSFixSuggestion
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  Message = WAIT['Message']
  QQmlJSFixSuggestion = WAIT['QQmlJSFixSuggestion']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlJSLogger(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSLogger: a plain Python object standing in front
  of one C++ QQmlJSLogger.

  What exists
  -----------

  Every function of Qt's QQmlJSLogger that has a ritual and that Python can
  call so far, 43 names in all: 'categories', 'builtinCategories',
  'registerCategory', 'hasWarnings', 'hasErrors', 'numWarnings', 'numErrors',
  'categorySeverity', 'setCategorySeverity', 'wasCategoryChanged',
  'compileErrorSeverity', 'setCompileErrorSeverity', 'compileErrorPrefix',
  'setCompileErrorPrefix', 'compileSkipPrefix', 'setCompileSkipPrefix',
  'log', 'logCompileError', 'logCompileSkip', 'ignoreWarnings', 'setSilent',
  'isSilent', 'setManualFlush', 'hasManualFlush', 'manualFlush',
  'setIsDisabled', 'isDisabled', 'setCode', 'code', 'setFilePath',
  'filePath', 'currentFunctionHasCompileError', 'currentFunctionWasSkipped',
  'currentFunctionHasErrorOrSkip', 'currentFunctionCompileErrorMessage',
  'currentFunctionCompileSkipMessage', 'startTransaction', 'commit',
  'rollback', 'finalizeFunction', 'printContext', 'printFix', 'countMessage'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QQmlJSLogger that Python can read are attributes, 17 in all:
  'm_filePath', 'm_code', 'm_pendingMessages', 'm_currentFunctionMessages',
  'm_archivedMessages', 'm_compileErrorPrefix', 'm_compileSkipPrefix',
  'm_numWarnings', 'm_numErrors', 'm_inTransaction', 'm_hasCompileError',
  'm_hasPendingCompileError', 'm_hasCompileSkip', 'm_isDisabled',
  'm_manualFlush', 'm_compileErrorSeverity', 'm_compileSkipSeverity'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSLogger::~QQmlJSLogger()': the destructor: Python never
    removes a C++ QQmlJSLogger.
  - Qt's 'void QQmlJSLogger::processMessages(QSpan<const
    QQmlJS::DiagnosticMessage> messages, const QQmlJS::LoggerWarningId id,
    const QQmlJS::SourceLocation &sourceLocation)': takes a type Python has
    no way to hand over yet.
  - Qt's 'void QQmlJSLogger::log(Message &&diagMsg, bool showContext, bool
    showFileName)': takes a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  6 of the 53 functions Qt declares: 4 forbidden; 2 a template.

  What to expect
  --------------

  - The C++ QQmlJSLogger is created at the first use, not by
    'QQmlJSLogger(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJSLogger.
  - Each name of Qt's QQmlJSLogger that has no cute function yet,
    'iterateAllMessages', 'iterateCurrentFunctionMessages',
    'processMessages', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def builtinCategories() -> QList[QQmlJS.LoggerCategory]:
    """
    Calls Qt's 'const QList<QQmlJS::LoggerCategory>
    &QQmlJSLogger::builtinCategories()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslogger.html#builtinCategories

    Returns
    -------

    QList[QQmlJS.LoggerCategory]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QQmlJS::LoggerCategory> &QQmlJSLogger::builtinCategories()
    address = Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN12QQmlJSLogger17builtinCategoriesEv',
    )
    return QList[QQmlJS.LoggerCategory]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSLogger'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSLogger, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_filePath = Field()
  m_code = Field()
  m_pendingMessages = Field()
  m_currentFunctionMessages = Field()
  m_archivedMessages = Field()
  m_compileErrorPrefix = Field()
  m_compileSkipPrefix = Field()
  m_numWarnings = Field()
  m_numErrors = Field()
  m_inTransaction = Field()
  m_hasCompileError = Field()
  m_hasPendingCompileError = Field()
  m_hasCompileSkip = Field()
  m_isDisabled = Field()
  m_manualFlush = Field()
  m_compileErrorSeverity = Field()
  m_compileSkipSeverity = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filePath.GET
  def _getM_filePath(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSLogger::m_filePath'.
    """
    #  reads the data member QString QQmlJSLogger::m_filePath
    return self.uglySide.call('ritual_get_12QQmlJSLogger10m_filePath')

  @m_code.GET
  def _getM_code(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSLogger::m_code'.
    """
    #  reads the data member QString QQmlJSLogger::m_code
    return self.uglySide.call('ritual_get_12QQmlJSLogger6m_code')

  @m_pendingMessages.GET
  def _getM_pendingMessages(self) -> QList[Message]:
    """
    Reads Qt's data member 'QList<Message> QQmlJSLogger::m_pendingMessages'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlJSLogger. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<Message> QQmlJSLogger::m_pendingMessages
    address = self.uglySide.call(
        'ritual_get_12QQmlJSLogger17m_pendingMessages',
    )
    from . import Message
    return QList[Message]._cuteInside(address, self)

  @m_currentFunctionMessages.GET
  def _getM_currentFunctionMessages(self) -> QList[Message]:
    """
    Reads Qt's data member 'QList<Message>
    QQmlJSLogger::m_currentFunctionMessages' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJSLogger. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Message>
    #      QQmlJSLogger::m_currentFunctionMessages
    address = self.uglySide.call(
        'ritual_get_12QQmlJSLogger25m_currentFunctionMessages',
    )
    from . import Message
    return QList[Message]._cuteInside(address, self)

  @m_archivedMessages.GET
  def _getM_archivedMessages(self) -> QList[Message]:
    """
    Reads Qt's data member 'QList<Message> QQmlJSLogger::m_archivedMessages'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlJSLogger. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<Message> QQmlJSLogger::m_archivedMessages
    address = self.uglySide.call(
        'ritual_get_12QQmlJSLogger18m_archivedMessages',
    )
    from . import Message
    return QList[Message]._cuteInside(address, self)

  @m_compileErrorPrefix.GET
  def _getM_compileErrorPrefix(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSLogger::m_compileErrorPrefix'.
    """
    #  reads the data member QString QQmlJSLogger::m_compileErrorPrefix
    return self.uglySide.call(
        'ritual_get_12QQmlJSLogger20m_compileErrorPrefix',
    )

  @m_compileSkipPrefix.GET
  def _getM_compileSkipPrefix(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSLogger::m_compileSkipPrefix'.
    """
    #  reads the data member QString QQmlJSLogger::m_compileSkipPrefix
    return self.uglySide.call(
        'ritual_get_12QQmlJSLogger19m_compileSkipPrefix',
    )

  @m_numWarnings.GET
  def _getM_numWarnings(self) -> int:
    """
    Reads Qt's data member 'qsizetype QQmlJSLogger::m_numWarnings'.
    """
    #  reads the data member qsizetype QQmlJSLogger::m_numWarnings
    return self.uglySide.call('ritual_get_12QQmlJSLogger13m_numWarnings')

  @m_numErrors.GET
  def _getM_numErrors(self) -> int:
    """
    Reads Qt's data member 'qsizetype QQmlJSLogger::m_numErrors'.
    """
    #  reads the data member qsizetype QQmlJSLogger::m_numErrors
    return self.uglySide.call('ritual_get_12QQmlJSLogger11m_numErrors')

  @m_inTransaction.GET
  def _getM_inTransaction(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSLogger::m_inTransaction'.
    """
    #  reads the data member bool QQmlJSLogger::m_inTransaction
    return self.uglySide.call('ritual_get_12QQmlJSLogger15m_inTransaction')

  @m_hasCompileError.GET
  def _getM_hasCompileError(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSLogger::m_hasCompileError'.
    """
    #  reads the data member bool QQmlJSLogger::m_hasCompileError
    return self.uglySide.call('ritual_get_12QQmlJSLogger17m_hasCompileError')

  @m_hasPendingCompileError.GET
  def _getM_hasPendingCompileError(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSLogger::m_hasPendingCompileError'.
    """
    #  reads the data member bool QQmlJSLogger::m_hasPendingCompileError
    return self.uglySide.call(
        'ritual_get_12QQmlJSLogger24m_hasPendingCompileError',
    )

  @m_hasCompileSkip.GET
  def _getM_hasCompileSkip(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSLogger::m_hasCompileSkip'.
    """
    #  reads the data member bool QQmlJSLogger::m_hasCompileSkip
    return self.uglySide.call('ritual_get_12QQmlJSLogger16m_hasCompileSkip')

  @m_isDisabled.GET
  def _getM_isDisabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSLogger::m_isDisabled'.
    """
    #  reads the data member bool QQmlJSLogger::m_isDisabled
    return self.uglySide.call('ritual_get_12QQmlJSLogger12m_isDisabled')

  @m_manualFlush.GET
  def _getM_manualFlush(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSLogger::m_manualFlush'.
    """
    #  reads the data member bool QQmlJSLogger::m_manualFlush
    return self.uglySide.call('ritual_get_12QQmlJSLogger13m_manualFlush')

  @m_compileErrorSeverity.GET
  def _getM_compileErrorSeverity(self) -> QQmlSA.WarningSeverity:
    """
    Reads Qt's data member 'QQmlJS::WarningSeverity
    QQmlJSLogger::m_compileErrorSeverity'.
    """
    #  reads the data member QQmlJS::WarningSeverity
    #      QQmlJSLogger::m_compileErrorSeverity
    return QQmlSA.WarningSeverity(self.uglySide.call(
        'ritual_get_12QQmlJSLogger22m_compileErrorSeverity',
    ))

  @m_compileSkipSeverity.GET
  def _getM_compileSkipSeverity(self) -> QQmlSA.WarningSeverity:
    """
    Reads Qt's data member 'QQmlJS::WarningSeverity
    QQmlJSLogger::m_compileSkipSeverity'.
    """
    #  reads the data member QQmlJS::WarningSeverity
    #      QQmlJSLogger::m_compileSkipSeverity
    return QQmlSA.WarningSeverity(self.uglySide.call(
        'ritual_get_12QQmlJSLogger21m_compileSkipSeverity',
    ))

  def categories(self) -> QList[QQmlJS.LoggerCategory]:
    """
    Calls Qt's 'QList<QQmlJS::LoggerCategory> QQmlJSLogger::categories()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#categories

    Returns
    -------

    QList[QQmlJS.LoggerCategory]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJS::LoggerCategory> QQmlJSLogger::categories() const
    address = self.uglySide.call('ritual_ZNK12QQmlJSLogger10categoriesEv')
    return QList[QQmlJS.LoggerCategory]._cuteOwning(address)

  def hasWarnings(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSLogger::hasWarnings() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#hasWarnings
    """
    #  bool QQmlJSLogger::hasWarnings() const
    return self.uglySide.call('ritual_ZNK12QQmlJSLogger11hasWarningsEv')

  def hasErrors(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSLogger::hasErrors() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#hasErrors
    """
    #  bool QQmlJSLogger::hasErrors() const
    return self.uglySide.call('ritual_ZNK12QQmlJSLogger9hasErrorsEv')

  def numWarnings(self) -> int:
    """
    Calls Qt's 'qsizetype QQmlJSLogger::numWarnings() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#numWarnings
    """
    #  qsizetype QQmlJSLogger::numWarnings() const
    return self.uglySide.call('ritual_ZNK12QQmlJSLogger11numWarningsEv')

  def numErrors(self) -> int:
    """
    Calls Qt's 'qsizetype QQmlJSLogger::numErrors() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#numErrors
    """
    #  qsizetype QQmlJSLogger::numErrors() const
    return self.uglySide.call('ritual_ZNK12QQmlJSLogger9numErrorsEv')

  @overload(WAIT['QQmlSA.LoggerWarningId'])
  def categorySeverity(
      self,
      id: QQmlSA.LoggerWarningId,
  ) -> QQmlSA.WarningSeverity:
    """
    Calls Qt's 'QQmlJS::WarningSeverity
    QQmlJSLogger::categorySeverity(QQmlJS::LoggerWarningId id) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#categorySeverity

    Parameters
    ----------

    id : QQmlSA.LoggerWarningId
      Passed on as a value: Qt reads the C++ QQmlSA::LoggerWarningId, which
      stays Python's own.

    Returns
    -------

    QQmlSA.WarningSeverity
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlSA.WarningSeverity(number)' gives.
    """
    #  QQmlJS::WarningSeverity
    #      QQmlJSLogger::categorySeverity(QQmlJS::LoggerWarningId id) const
    return QQmlSA.WarningSeverity(self.uglySide.call(
        'ritual_ZNK12QQmlJSLogger16categorySeverityEN6QQmlSA15LoggerWarning'
        'IdE',
        self._valueOf(id),
    ))

  @overload(WAIT['QQmlSA.LoggerWarningId'])
  def wasCategoryChanged(self, id: QQmlSA.LoggerWarningId) -> bool:
    """
    Calls Qt's 'bool QQmlJSLogger::wasCategoryChanged(QQmlJS::LoggerWarningId
    id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslogger.html#wasCategoryChanged

    Parameters
    ----------

    id : QQmlSA.LoggerWarningId
      Passed on as a value: Qt reads the C++ QQmlSA::LoggerWarningId, which
      stays Python's own.
    """
    #  bool QQmlJSLogger::wasCategoryChanged(QQmlJS::LoggerWarningId id)
    #      const
    return self.uglySide.call(
        'ritual_ZNK12QQmlJSLogger18wasCategoryChangedEN6QQmlSA15LoggerWarni'
        'ngIdE',
        self._valueOf(id),
    )

  def compileErrorSeverity(self) -> QQmlSA.WarningSeverity:
    """
    Calls Qt's 'QQmlJS::WarningSeverity QQmlJSLogger::compileErrorSeverity()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslogger.html#compileErrorSeverity

    Returns
    -------

    QQmlSA.WarningSeverity
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlSA.WarningSeverity(number)' gives.
    """
    #  QQmlJS::WarningSeverity QQmlJSLogger::compileErrorSeverity() const
    return QQmlSA.WarningSeverity(self.uglySide.call(
        'ritual_ZNK12QQmlJSLogger20compileErrorSeverityEv',
    ))

  def compileErrorPrefix(self) -> str:
    """
    Calls Qt's 'QString QQmlJSLogger::compileErrorPrefix() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslogger.html#compileErrorPrefix

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSLogger::compileErrorPrefix() const
    return self.uglySide.call(
        'ritual_ZNK12QQmlJSLogger18compileErrorPrefixEv',
    )

  def compileSkipPrefix(self) -> str:
    """
    Calls Qt's 'QString QQmlJSLogger::compileSkipPrefix() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslogger.html#compileSkipPrefix

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSLogger::compileSkipPrefix() const
    return self.uglySide.call(
        'ritual_ZNK12QQmlJSLogger17compileSkipPrefixEv',
    )

  def isSilent(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSLogger::isSilent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#isSilent
    """
    #  bool QQmlJSLogger::isSilent() const
    return self.uglySide.call('ritual_ZNK12QQmlJSLogger8isSilentEv')

  def hasManualFlush(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSLogger::hasManualFlush() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#hasManualFlush
    """
    #  bool QQmlJSLogger::hasManualFlush() const
    return self.uglySide.call('ritual_ZNK12QQmlJSLogger14hasManualFlushEv')

  def isDisabled(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSLogger::isDisabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#isDisabled
    """
    #  bool QQmlJSLogger::isDisabled() const
    return self.uglySide.call('ritual_ZNK12QQmlJSLogger10isDisabledEv')

  def code(self) -> str:
    """
    Calls Qt's 'QString QQmlJSLogger::code() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#code

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSLogger::code() const
    return self.uglySide.call('ritual_ZNK12QQmlJSLogger4codeEv')

  def filePath(self) -> str:
    """
    Calls Qt's 'QString QQmlJSLogger::filePath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#filePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSLogger::filePath() const
    return self.uglySide.call('ritual_ZNK12QQmlJSLogger8filePathEv')

  def currentFunctionHasCompileError(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSLogger::currentFunctionHasCompileError() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslogger.html#currentFunctionHasCompileError
    """
    #  bool QQmlJSLogger::currentFunctionHasCompileError() const
    return self.uglySide.call(
        'ritual_ZNK12QQmlJSLogger30currentFunctionHasCompileErrorEv',
    )

  def currentFunctionWasSkipped(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSLogger::currentFunctionWasSkipped() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslogger.html#currentFunctionWasSkipped
    """
    #  bool QQmlJSLogger::currentFunctionWasSkipped() const
    return self.uglySide.call(
        'ritual_ZNK12QQmlJSLogger25currentFunctionWasSkippedEv',
    )

  def currentFunctionHasErrorOrSkip(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSLogger::currentFunctionHasErrorOrSkip() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslogger.html#currentFunctionHasErrorOrSkip
    """
    #  bool QQmlJSLogger::currentFunctionHasErrorOrSkip() const
    return self.uglySide.call(
        'ritual_ZNK12QQmlJSLogger29currentFunctionHasErrorOrSkipEv',
    )

  def currentFunctionCompileErrorMessage(self) -> str:
    """
    Calls Qt's 'QString QQmlJSLogger::currentFunctionCompileErrorMessage()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslogger.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSLogger::currentFunctionCompileErrorMessage() const
    return self.uglySide.call(
        'ritual_ZNK12QQmlJSLogger34currentFunctionCompileErrorMessageEv',
    )

  def currentFunctionCompileSkipMessage(self) -> str:
    """
    Calls Qt's 'QString QQmlJSLogger::currentFunctionCompileSkipMessage()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslogger.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSLogger::currentFunctionCompileSkipMessage() const
    return self.uglySide.call(
        'ritual_ZNK12QQmlJSLogger33currentFunctionCompileSkipMessageEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filePath.SET
  def _setM_filePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSLogger::m_filePath'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_filePath', value, str)
    #  writes the data member QString QQmlJSLogger::m_filePath
    self.uglySide.call('ritual_set_12QQmlJSLogger10m_filePath', value)

  @m_code.SET
  def _setM_code(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSLogger::m_code'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_code', value, str)
    #  writes the data member QString QQmlJSLogger::m_code
    self.uglySide.call('ritual_set_12QQmlJSLogger6m_code', value)

  @m_pendingMessages.SET
  def _setM_pendingMessages(self, value: QList[Message]) -> None:
    """
    Writes Qt's data member 'QList<Message> QQmlJSLogger::m_pendingMessages'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import Message
    if isinstance(value, (list, tuple)):
      value = QList[Message](value)
    if not isinstance(value, QList[Message]):
      raise TypeException('m_pendingMessages', value, QList[Message])
    #  writes the data member QList<Message> QQmlJSLogger::m_pendingMessages
    self.uglySide.call(
        'ritual_set_12QQmlJSLogger17m_pendingMessages', self._valueOf(value),
    )

  @m_currentFunctionMessages.SET
  def _setM_currentFunctionMessages(self, value: QList[Message]) -> None:
    """
    Writes Qt's data member 'QList<Message>
    QQmlJSLogger::m_currentFunctionMessages'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import Message
    if isinstance(value, (list, tuple)):
      value = QList[Message](value)
    if not isinstance(value, QList[Message]):
      raise TypeException('m_currentFunctionMessages', value, QList[Message])
    #  writes the data member QList<Message>
    #      QQmlJSLogger::m_currentFunctionMessages
    self.uglySide.call(
        'ritual_set_12QQmlJSLogger25m_currentFunctionMessages',
        self._valueOf(value),
    )

  @m_archivedMessages.SET
  def _setM_archivedMessages(self, value: QList[Message]) -> None:
    """
    Writes Qt's data member 'QList<Message>
    QQmlJSLogger::m_archivedMessages'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import Message
    if isinstance(value, (list, tuple)):
      value = QList[Message](value)
    if not isinstance(value, QList[Message]):
      raise TypeException('m_archivedMessages', value, QList[Message])
    #  writes the data member QList<Message> QQmlJSLogger::m_archivedMessages
    self.uglySide.call(
        'ritual_set_12QQmlJSLogger18m_archivedMessages',
        self._valueOf(value),
    )

  @m_compileErrorPrefix.SET
  def _setM_compileErrorPrefix(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSLogger::m_compileErrorPrefix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_compileErrorPrefix', value, str)
    #  writes the data member QString QQmlJSLogger::m_compileErrorPrefix
    self.uglySide.call(
        'ritual_set_12QQmlJSLogger20m_compileErrorPrefix', value,
    )

  @m_compileSkipPrefix.SET
  def _setM_compileSkipPrefix(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSLogger::m_compileSkipPrefix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_compileSkipPrefix', value, str)
    #  writes the data member QString QQmlJSLogger::m_compileSkipPrefix
    self.uglySide.call(
        'ritual_set_12QQmlJSLogger19m_compileSkipPrefix', value,
    )

  @m_numWarnings.SET
  def _setM_numWarnings(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QQmlJSLogger::m_numWarnings'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_numWarnings', value, int)
    #  writes the data member qsizetype QQmlJSLogger::m_numWarnings
    self.uglySide.call('ritual_set_12QQmlJSLogger13m_numWarnings', value)

  @m_numErrors.SET
  def _setM_numErrors(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QQmlJSLogger::m_numErrors'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_numErrors', value, int)
    #  writes the data member qsizetype QQmlJSLogger::m_numErrors
    self.uglySide.call('ritual_set_12QQmlJSLogger11m_numErrors', value)

  @m_inTransaction.SET
  def _setM_inTransaction(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSLogger::m_inTransaction'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_inTransaction', value, bool)
    #  writes the data member bool QQmlJSLogger::m_inTransaction
    self.uglySide.call('ritual_set_12QQmlJSLogger15m_inTransaction', value)

  @m_hasCompileError.SET
  def _setM_hasCompileError(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSLogger::m_hasCompileError'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasCompileError', value, bool)
    #  writes the data member bool QQmlJSLogger::m_hasCompileError
    self.uglySide.call('ritual_set_12QQmlJSLogger17m_hasCompileError', value)

  @m_hasPendingCompileError.SET
  def _setM_hasPendingCompileError(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSLogger::m_hasPendingCompileError'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasPendingCompileError', value, bool)
    #  writes the data member bool QQmlJSLogger::m_hasPendingCompileError
    self.uglySide.call(
        'ritual_set_12QQmlJSLogger24m_hasPendingCompileError', value,
    )

  @m_hasCompileSkip.SET
  def _setM_hasCompileSkip(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSLogger::m_hasCompileSkip'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasCompileSkip', value, bool)
    #  writes the data member bool QQmlJSLogger::m_hasCompileSkip
    self.uglySide.call('ritual_set_12QQmlJSLogger16m_hasCompileSkip', value)

  @m_isDisabled.SET
  def _setM_isDisabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSLogger::m_isDisabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isDisabled', value, bool)
    #  writes the data member bool QQmlJSLogger::m_isDisabled
    self.uglySide.call('ritual_set_12QQmlJSLogger12m_isDisabled', value)

  @m_manualFlush.SET
  def _setM_manualFlush(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSLogger::m_manualFlush'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_manualFlush', value, bool)
    #  writes the data member bool QQmlJSLogger::m_manualFlush
    self.uglySide.call('ritual_set_12QQmlJSLogger13m_manualFlush', value)

  @m_compileErrorSeverity.SET
  def _setM_compileErrorSeverity(
      self,
      value: QQmlSA.WarningSeverity,
  ) -> None:
    """
    Writes Qt's data member 'QQmlJS::WarningSeverity
    QQmlJSLogger::m_compileErrorSeverity'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlSA.WarningSeverity):
      raise TypeException(
          'm_compileErrorSeverity', value, QQmlSA.WarningSeverity)
    #  writes the data member QQmlJS::WarningSeverity
    #      QQmlJSLogger::m_compileErrorSeverity
    self.uglySide.call(
        'ritual_set_12QQmlJSLogger22m_compileErrorSeverity', value.value,
    )

  @m_compileSkipSeverity.SET
  def _setM_compileSkipSeverity(self, value: QQmlSA.WarningSeverity) -> None:
    """
    Writes Qt's data member 'QQmlJS::WarningSeverity
    QQmlJSLogger::m_compileSkipSeverity'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlSA.WarningSeverity):
      raise TypeException(
          'm_compileSkipSeverity', value, QQmlSA.WarningSeverity)
    #  writes the data member QQmlJS::WarningSeverity
    #      QQmlJSLogger::m_compileSkipSeverity
    self.uglySide.call(
        'ritual_set_12QQmlJSLogger21m_compileSkipSeverity', value.value,
    )

  @overload(WAIT['QQmlSA.LoggerWarningId'], QQmlSA.WarningSeverity)
  def setCategorySeverity(
      self,
      id: QQmlSA.LoggerWarningId,
      severity: QQmlSA.WarningSeverity,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSLogger::setCategorySeverity(QQmlJS::LoggerWarningId id,
    QQmlJS::WarningSeverity severity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslogger.html#setCategorySeverity

    Parameters
    ----------

    id : QQmlSA.LoggerWarningId
      Passed on as a value: Qt reads the C++ QQmlSA::LoggerWarningId, which
      stays Python's own.

    severity : QQmlSA.WarningSeverity
      Passed on as its number.
    """
    #  void QQmlJSLogger::setCategorySeverity(QQmlJS::LoggerWarningId id,
    #      QQmlJS::WarningSeverity severity)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger19setCategorySeverityEN6QQmlSA15LoggerWarni'
        'ngIdENS0_15WarningSeverityE',
        self._valueOf(id), severity.value,
    )

  @overload(QQmlSA.WarningSeverity)
  def setCompileErrorSeverity(
      self,
      severity: QQmlSA.WarningSeverity,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSLogger::setCompileErrorSeverity(QQmlJS::WarningSeverity severity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslogger.html#setCompileErrorSeverity

    Parameters
    ----------

    severity : QQmlSA.WarningSeverity
      Passed on as its number.
    """
    #  void QQmlJSLogger::setCompileErrorSeverity(QQmlJS::WarningSeverity
    #      severity)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger23setCompileErrorSeverityEN6QQmlSA15Warning'
        'SeverityE',
        severity.value,
    )

  @overload(str)
  def setCompileErrorPrefix(self, prefix: str) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::setCompileErrorPrefix(const QString
    &prefix)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslogger.html#setCompileErrorPrefix

    Parameters
    ----------

    prefix : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSLogger::setCompileErrorPrefix(const QString &prefix)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger21setCompileErrorPrefixERK7QString', prefix,
    )

  @overload(str)
  def setCompileSkipPrefix(self, prefix: str) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::setCompileSkipPrefix(const QString
    &prefix)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslogger.html#setCompileSkipPrefix

    Parameters
    ----------

    prefix : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSLogger::setCompileSkipPrefix(const QString &prefix)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger20setCompileSkipPrefixERK7QString', prefix,
    )

  @overload(bool)
  def setSilent(self, silent: bool) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::setSilent(bool silent)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#setSilent

    Parameters
    ----------

    silent : bool
      Passed on as it is.
    """
    #  void QQmlJSLogger::setSilent(bool silent)
    self.uglySide.call('ritual_ZN12QQmlJSLogger9setSilentEb', silent)

  @overload(bool)
  def setManualFlush(self, manualFlush: bool) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::setManualFlush(bool manualFlush)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#setManualFlush

    Parameters
    ----------

    manualFlush : bool
      Passed on as it is.
    """
    #  void QQmlJSLogger::setManualFlush(bool manualFlush)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger14setManualFlushEb', manualFlush,
    )

  @overload(bool)
  def setIsDisabled(self, isDisabled: bool) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::setIsDisabled(bool isDisabled)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#setIsDisabled

    Parameters
    ----------

    isDisabled : bool
      Passed on as it is.
    """
    #  void QQmlJSLogger::setIsDisabled(bool isDisabled)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger13setIsDisabledEb', isDisabled,
    )

  @overload(str)
  def setCode(self, code: str) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::setCode(const QString &code)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#setCode

    Parameters
    ----------

    code : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSLogger::setCode(const QString &code)
    self.uglySide.call('ritual_ZN12QQmlJSLogger7setCodeERK7QString', code)

  @overload(str)
  def setFilePath(self, filePath: str) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::setFilePath(const QString &filePath)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#setFilePath

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSLogger::setFilePath(const QString &filePath)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger11setFilePathERK7QString', filePath,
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
    Notes what was given, for Qt's 'QQmlJSLogger::QQmlJSLogger()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#QQmlJSLogger
    """
    #  QQmlJSLogger::QQmlJSLogger()
    self._noteCreation(QQmlJSLogger, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN12QQmlJSLoggerC1Ev',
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

  @overload(WAIT['QQmlJS.LoggerCategory'])
  def registerCategory(self, category: QQmlJS.LoggerCategory) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::registerCategory(const
    QQmlJS::LoggerCategory &category)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#registerCategory

    Parameters
    ----------

    category : QQmlJS.LoggerCategory
      Passed on as a value: Qt reads the C++ QQmlJS::LoggerCategory, which
      stays Python's own.
    """
    #  void QQmlJSLogger::registerCategory(const QQmlJS::LoggerCategory
    #      &category)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger16registerCategoryERKN6QQmlJS14LoggerCatego'
        'ryE',
        self._valueOf(category),
    )

  @overload(
      str, WAIT['QQmlSA.LoggerWarningId'], WAIT['QQmlJS.SourceLocation'],
      bool, bool, QQmlJSFixSuggestion, int,
  )
  @overload(
      str, WAIT['QQmlSA.LoggerWarningId'], WAIT['QQmlJS.SourceLocation'],
      bool, bool, QQmlJSFixSuggestion, NoneType,
  )
  @overload(
      str, WAIT['QQmlSA.LoggerWarningId'], WAIT['QQmlJS.SourceLocation'],
      bool, bool, NoneType, int,
  )
  @overload(
      str, WAIT['QQmlSA.LoggerWarningId'], WAIT['QQmlJS.SourceLocation'],
      bool, bool, NoneType, NoneType,
  )
  def log(
      self,
      message: str,
      id: QQmlSA.LoggerWarningId,
      srcLocation: QQmlJS.SourceLocation,
      showContext: bool,
      showFileName: bool,
      suggestion: Optional[QQmlJSFixSuggestion],
      customLineForDisabling: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::log(const QString &message,
    QQmlJS::LoggerWarningId id, const QQmlJS::SourceLocation &srcLocation,
    bool showContext, bool showFileName, const
    std::optional<QQmlJSFixSuggestion> &suggestion, std::optional<quint32>
    customLineForDisabling)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#log

    Parameters
    ----------

    message : str
      Passed on as it is: a QString is made of it for the call.

    id : QQmlSA.LoggerWarningId
      Passed on as a value: Qt reads the C++ QQmlSA::LoggerWarningId, which
      stays Python's own.

    srcLocation : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    showContext : bool
      Passed on as it is.

    showFileName : bool
      Passed on as it is.

    suggestion : Optional[QQmlJSFixSuggestion]
      Passed on as a value: Qt reads the C++ QQmlJSFixSuggestion, which stays
      Python's own. None is passed on as no value.

    customLineForDisabling : Optional[int]
      Passed on as it is. None is passed on as no value.
    """
    #  void QQmlJSLogger::log(const QString &message, QQmlJS::LoggerWarningId
    #      id, const QQmlJS::SourceLocation &srcLocation, bool showContext,
    #      bool showFileName, const std::optional<QQmlJSFixSuggestion>
    #      &suggestion, std::optional<quint32> customLineForDisabling)
    customLineForDisabling = self._memoryOf(
        None if customLineForDisabling is None else [customLineForDisabling], ctypes.c_ulonglong)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger3logERK7QStringN6QQmlSA15LoggerWarningIdERK'
        'N6QQmlJS14SourceLocationEbbRKSt8optionalI19QQmlJSFixSuggestionES9_'
        'IjE',
        message, self._valueOf(id), self._valueOf(srcLocation), showContext,
        showFileName, None if suggestion is None else
        self._valueOf(suggestion), customLineForDisabling[0],
    )

  @overload(str, WAIT['QQmlJS.SourceLocation'])
  def logCompileError(
      self,
      message: str,
      srcLocation: QQmlJS.SourceLocation,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::logCompileError(const QString &message,
    const QQmlJS::SourceLocation &srcLocation)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#logCompileError

    Parameters
    ----------

    message : str
      Passed on as it is: a QString is made of it for the call.

    srcLocation : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.
    """
    #  void QQmlJSLogger::logCompileError(const QString &message, const
    #      QQmlJS::SourceLocation &srcLocation)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger15logCompileErrorERK7QStringRKN6QQmlJS14Sou'
        'rceLocationE',
        message, self._valueOf(srcLocation),
    )

  @overload(str, WAIT['QQmlJS.SourceLocation'])
  def logCompileSkip(
      self,
      message: str,
      srcLocation: QQmlJS.SourceLocation,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::logCompileSkip(const QString &message,
    const QQmlJS::SourceLocation &srcLocation)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#logCompileSkip

    Parameters
    ----------

    message : str
      Passed on as it is: a QString is made of it for the call.

    srcLocation : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.
    """
    #  void QQmlJSLogger::logCompileSkip(const QString &message, const
    #      QQmlJS::SourceLocation &srcLocation)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger14logCompileSkipERK7QStringRKN6QQmlJS14Sour'
        'ceLocationE',
        message, self._valueOf(srcLocation),
    )

  @overload(int, QSet[str])
  def ignoreWarnings(self, line: int, categories: QSet[str]) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::ignoreWarnings(uint32_t line, const
    QSet<QString> &categories)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#ignoreWarnings

    Parameters
    ----------

    line : int
      Passed on as it is.

    categories : QSet[str]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QQmlJSLogger::ignoreWarnings(uint32_t line, const QSet<QString>
    #      &categories)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger14ignoreWarningsEjRK4QSetI7QStringE',
        line, self._valueOf(categories),
    )

  def manualFlush(self) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::manualFlush()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#manualFlush
    """
    #  void QQmlJSLogger::manualFlush()
    self.uglySide.call('ritual_ZN12QQmlJSLogger11manualFlushEv')

  def startTransaction(self) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::startTransaction()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#startTransaction
    """
    #  void QQmlJSLogger::startTransaction()
    self.uglySide.call('ritual_ZN12QQmlJSLogger16startTransactionEv')

  def commit(self) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::commit()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#commit
    """
    #  void QQmlJSLogger::commit()
    self.uglySide.call('ritual_ZN12QQmlJSLogger6commitEv')

  def rollback(self) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::rollback()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#rollback
    """
    #  void QQmlJSLogger::rollback()
    self.uglySide.call('ritual_ZN12QQmlJSLogger8rollbackEv')

  def finalizeFunction(self) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::finalizeFunction()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#finalizeFunction
    """
    #  void QQmlJSLogger::finalizeFunction()
    self.uglySide.call('ritual_ZN12QQmlJSLogger16finalizeFunctionEv')

  @overload(WAIT['QQmlJS.SourceLocation'])
  def printContext(self, location: QQmlJS.SourceLocation) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::printContext(const QQmlJS::SourceLocation
    &location)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#printContext

    Parameters
    ----------

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.
    """
    #  void QQmlJSLogger::printContext(const QQmlJS::SourceLocation
    #      &location)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger12printContextERKN6QQmlJS14SourceLocationE',
        self._valueOf(location),
    )

  @overload(QQmlJSFixSuggestion)
  def printFix(self, fix: QQmlJSFixSuggestion) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::printFix(const QQmlJSFixSuggestion &fix)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#printFix

    Parameters
    ----------

    fix : QQmlJSFixSuggestion
      Passed on as a value: Qt reads the C++ QQmlJSFixSuggestion, which stays
      Python's own.
    """
    #  void QQmlJSLogger::printFix(const QQmlJSFixSuggestion &fix)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger8printFixERK19QQmlJSFixSuggestion',
        self._valueOf(fix),
    )

  @overload(Message)
  def countMessage(self, message: Message) -> None:
    """
    Calls Qt's 'void QQmlJSLogger::countMessage(const Message &message)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljslogger.html#countMessage

    Parameters
    ----------

    message : Message
      Passed on as a value: Qt reads the C++ Message, which stays Python's
      own.
    """
    #  void QQmlJSLogger::countMessage(const Message &message)
    self.uglySide.call(
        'ritual_ZN12QQmlJSLogger12countMessageERK7Message',
        self._valueOf(message),
    )

  @staticmethod
  def iterateAllMessages(*__, **_) -> Never:
    """
    Qt's 'QQmlJSLogger::iterateAllMessages': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QQmlJSLogger.iterateAllMessages' has no cute function yet. Qt's "
        "'QQmlJSLogger::iterateAllMessages': a template: a pattern and no "
        "single function.")

  @staticmethod
  def iterateCurrentFunctionMessages(*__, **_) -> Never:
    """
    Qt's 'QQmlJSLogger::iterateCurrentFunctionMessages': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QQmlJSLogger.iterateCurrentFunctionMessages' has no cute function "
        "yet. Qt's 'QQmlJSLogger::iterateCurrentFunctionMessages': a "
        "template: a pattern and no single function.")

  @staticmethod
  def processMessages(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSLogger::processMessages(QSpan<const
    QQmlJS::DiagnosticMessage> messages, const QQmlJS::LoggerWarningId id,
    const QQmlJS::SourceLocation &sourceLocation)': takes a type Python has
    no way to hand over yet.
    """
    raise NotImplementedError(
        "'QQmlJSLogger.processMessages' has no cute function yet. Qt's "
        "'void QQmlJSLogger::processMessages(QSpan<const "
        "QQmlJS::DiagnosticMessage> messages, const QQmlJS::LoggerWarningId "
        "id, const QQmlJS::SourceLocation &sourceLocation)': takes a type "
        "Python has no way to hand over yet.")
