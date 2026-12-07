//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljslogger_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljslogger_p.h>
#include <QtQmlCompiler/private/qqmljsloggingutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/qqmljsloggingutils.h>
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QList>
#include <QtCore/QString>
#include <optional>
#include <QtCore/QSpan>

//  QList<QQmlJS::LoggerCategory> QQmlJSLogger::categories() const
extern "C" Q_DECL_EXPORT
QList<QQmlJS::LoggerCategory> *ritual_ZNK12QQmlJSLogger10categoriesEv(
    const QQmlJSLogger *self) {
  return new QList<QQmlJS::LoggerCategory>(self->categories());
}

//  const QList<QQmlJS::LoggerCategory> &QQmlJSLogger::builtinCategories()
extern "C" Q_DECL_EXPORT
const QList<QQmlJS::LoggerCategory> *ritual_ZN12QQmlJSLogger17builtinCategoriesEv() {
  return &(QQmlJSLogger::builtinCategories());
}

//  void QQmlJSLogger::registerCategory(const QQmlJS::LoggerCategory
//      &category)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger16registerCategoryERKN6QQmlJS14LoggerCategoryE(
    QQmlJSLogger *self,
    const QQmlJS::LoggerCategory *category) {
  self->registerCategory(*category);
}

//  QQmlJSLogger::QQmlJSLogger()
extern "C" Q_DECL_EXPORT
QQmlJSLogger *ritual_ZN12QQmlJSLoggerC1Ev() {
  return new QQmlJSLogger();
}

//  QQmlJSLogger::~QQmlJSLogger()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLoggerD1Ev(QQmlJSLogger *self) {
  delete self;
}

//  bool QQmlJSLogger::hasWarnings() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QQmlJSLogger11hasWarningsEv(const QQmlJSLogger *self) {
  return self->hasWarnings();
}

//  bool QQmlJSLogger::hasErrors() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QQmlJSLogger9hasErrorsEv(const QQmlJSLogger *self) {
  return self->hasErrors();
}

//  qsizetype QQmlJSLogger::numWarnings() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK12QQmlJSLogger11numWarningsEv(const QQmlJSLogger *self) {
  return self->numWarnings();
}

//  qsizetype QQmlJSLogger::numErrors() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK12QQmlJSLogger9numErrorsEv(const QQmlJSLogger *self) {
  return self->numErrors();
}

//  QQmlJS::WarningSeverity
//      QQmlJSLogger::categorySeverity(QQmlJS::LoggerWarningId id) const
extern "C" Q_DECL_EXPORT
QQmlJS::WarningSeverity ritual_ZNK12QQmlJSLogger16categorySeverityEN6QQmlSA15LoggerWarningIdE(
    const QQmlJSLogger *self,
    const QQmlSA::LoggerWarningId *id) {
  return self->categorySeverity(*id);
}

//  void QQmlJSLogger::setCategorySeverity(QQmlJS::LoggerWarningId id,
//      QQmlJS::WarningSeverity severity)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger19setCategorySeverityEN6QQmlSA15LoggerWarningIdENS0_15WarningSeverityE(
    QQmlJSLogger *self,
    const QQmlSA::LoggerWarningId *id,
    QQmlJS::WarningSeverity severity) {
  self->setCategorySeverity(*id, severity);
}

//  bool QQmlJSLogger::wasCategoryChanged(QQmlJS::LoggerWarningId id) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QQmlJSLogger18wasCategoryChangedEN6QQmlSA15LoggerWarningIdE(
    const QQmlJSLogger *self,
    const QQmlSA::LoggerWarningId *id) {
  return self->wasCategoryChanged(*id);
}

//  QQmlJS::WarningSeverity QQmlJSLogger::compileErrorSeverity() const
extern "C" Q_DECL_EXPORT
QQmlJS::WarningSeverity ritual_ZNK12QQmlJSLogger20compileErrorSeverityEv(
    const QQmlJSLogger *self) {
  return self->compileErrorSeverity();
}

//  void QQmlJSLogger::setCompileErrorSeverity(QQmlJS::WarningSeverity
//      severity)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger23setCompileErrorSeverityEN6QQmlSA15WarningSeverityE(
    QQmlJSLogger *self,
    QQmlJS::WarningSeverity severity) {
  self->setCompileErrorSeverity(severity);
}

//  QString QQmlJSLogger::compileErrorPrefix() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QQmlJSLogger18compileErrorPrefixEv(
    const QQmlJSLogger *self) {
  return new QString(self->compileErrorPrefix());
}

//  void QQmlJSLogger::setCompileErrorPrefix(const QString &prefix)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger21setCompileErrorPrefixERK7QString(
    QQmlJSLogger *self,
    const QString *prefix) {
  self->setCompileErrorPrefix(*prefix);
}

//  QString QQmlJSLogger::compileSkipPrefix() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QQmlJSLogger17compileSkipPrefixEv(
    const QQmlJSLogger *self) {
  return new QString(self->compileSkipPrefix());
}

//  void QQmlJSLogger::setCompileSkipPrefix(const QString &prefix)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger20setCompileSkipPrefixERK7QString(
    QQmlJSLogger *self,
    const QString *prefix) {
  self->setCompileSkipPrefix(*prefix);
}

//  void QQmlJSLogger::log(const QString &message, QQmlJS::LoggerWarningId
//      id, const QQmlJS::SourceLocation &srcLocation, bool showContext, bool
//      showFileName, const std::optional<QQmlJSFixSuggestion> &suggestion,
//      std::optional<quint32> customLineForDisabling)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger3logERK7QStringN6QQmlSA15LoggerWarningIdERKN6QQmlJS14SourceLocationEbbRKSt8optionalI19QQmlJSFixSuggestionES9_IjE(
    QQmlJSLogger *self,
    const QString *message,
    const QQmlSA::LoggerWarningId *id,
    const QQmlJS::SourceLocation *srcLocation,
    bool showContext,
    bool showFileName,
    const QQmlJSFixSuggestion *suggestion,
    const unsigned long long *customLineForDisabling) {
  self->log(
      *message,
      *id,
      *srcLocation,
      showContext,
      showFileName,
      suggestion ? std::optional<QQmlJSFixSuggestion>(*suggestion) : std::optional<QQmlJSFixSuggestion>(),
      customLineForDisabling ? std::optional<quint32>(static_cast<quint32>(*customLineForDisabling)) : std::optional<quint32>());
}

//  void QQmlJSLogger::logCompileError(const QString &message, const
//      QQmlJS::SourceLocation &srcLocation)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger15logCompileErrorERK7QStringRKN6QQmlJS14SourceLocationE(
    QQmlJSLogger *self,
    const QString *message,
    const QQmlJS::SourceLocation *srcLocation) {
  self->logCompileError(*message, *srcLocation);
}

//  void QQmlJSLogger::logCompileSkip(const QString &message, const
//      QQmlJS::SourceLocation &srcLocation)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger14logCompileSkipERK7QStringRKN6QQmlJS14SourceLocationE(
    QQmlJSLogger *self,
    const QString *message,
    const QQmlJS::SourceLocation *srcLocation) {
  self->logCompileSkip(*message, *srcLocation);
}

//  void QQmlJSLogger::processMessages(QSpan<const QQmlJS::DiagnosticMessage>
//      messages, const QQmlJS::LoggerWarningId id, const
//      QQmlJS::SourceLocation &sourceLocation)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger15processMessagesE5QSpanIKN6QQmlJS17DiagnosticMessageELm18446744073709551615EEN6QQmlSA15LoggerWarningIdERKNS1_14SourceLocationE(
    QQmlJSLogger *self,
    const QSpan<const QQmlJS::DiagnosticMessage> *messages,
    const QQmlSA::LoggerWarningId *id,
    const QQmlJS::SourceLocation *sourceLocation) {
  self->processMessages(*messages, *id, *sourceLocation);
}

//  void QQmlJSLogger::ignoreWarnings(uint32_t line, const QSet<QString>
//      &categories)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger14ignoreWarningsEjRK4QSetI7QStringE(
    QQmlJSLogger *self,
    uint32_t line,
    const QSet<QString> *categories) {
  self->ignoreWarnings(line, *categories);
}

//  void QQmlJSLogger::setSilent(bool silent)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger9setSilentEb(QQmlJSLogger *self, bool silent) {
  self->setSilent(silent);
}

//  bool QQmlJSLogger::isSilent() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QQmlJSLogger8isSilentEv(const QQmlJSLogger *self) {
  return self->isSilent();
}

//  void QQmlJSLogger::setManualFlush(bool manualFlush)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger14setManualFlushEb(
    QQmlJSLogger *self,
    bool manualFlush) {
  self->setManualFlush(manualFlush);
}

//  bool QQmlJSLogger::hasManualFlush() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QQmlJSLogger14hasManualFlushEv(const QQmlJSLogger *self) {
  return self->hasManualFlush();
}

//  void QQmlJSLogger::manualFlush()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger11manualFlushEv(QQmlJSLogger *self) {
  self->manualFlush();
}

//  void QQmlJSLogger::setIsDisabled(bool isDisabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger13setIsDisabledEb(
    QQmlJSLogger *self,
    bool isDisabled) {
  self->setIsDisabled(isDisabled);
}

//  bool QQmlJSLogger::isDisabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QQmlJSLogger10isDisabledEv(const QQmlJSLogger *self) {
  return self->isDisabled();
}

//  void QQmlJSLogger::setCode(const QString &code)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger7setCodeERK7QString(
    QQmlJSLogger *self,
    const QString *code) {
  self->setCode(*code);
}

//  QString QQmlJSLogger::code() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QQmlJSLogger4codeEv(const QQmlJSLogger *self) {
  return new QString(self->code());
}

//  void QQmlJSLogger::setFilePath(const QString &filePath)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger11setFilePathERK7QString(
    QQmlJSLogger *self,
    const QString *filePath) {
  self->setFilePath(*filePath);
}

//  QString QQmlJSLogger::filePath() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QQmlJSLogger8filePathEv(const QQmlJSLogger *self) {
  return new QString(self->filePath());
}

//  bool QQmlJSLogger::currentFunctionHasCompileError() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QQmlJSLogger30currentFunctionHasCompileErrorEv(
    const QQmlJSLogger *self) {
  return self->currentFunctionHasCompileError();
}

//  bool QQmlJSLogger::currentFunctionWasSkipped() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QQmlJSLogger25currentFunctionWasSkippedEv(
    const QQmlJSLogger *self) {
  return self->currentFunctionWasSkipped();
}

//  bool QQmlJSLogger::currentFunctionHasErrorOrSkip() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QQmlJSLogger29currentFunctionHasErrorOrSkipEv(
    const QQmlJSLogger *self) {
  return self->currentFunctionHasErrorOrSkip();
}

//  QString QQmlJSLogger::currentFunctionCompileErrorMessage() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QQmlJSLogger34currentFunctionCompileErrorMessageEv(
    const QQmlJSLogger *self) {
  return new QString(self->currentFunctionCompileErrorMessage());
}

//  QString QQmlJSLogger::currentFunctionCompileSkipMessage() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QQmlJSLogger33currentFunctionCompileSkipMessageEv(
    const QQmlJSLogger *self) {
  return new QString(self->currentFunctionCompileSkipMessage());
}

//  void QQmlJSLogger::startTransaction()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger16startTransactionEv(QQmlJSLogger *self) {
  self->startTransaction();
}

//  void QQmlJSLogger::commit()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger6commitEv(QQmlJSLogger *self) {
  self->commit();
}

//  void QQmlJSLogger::rollback()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger8rollbackEv(QQmlJSLogger *self) {
  self->rollback();
}

//  void QQmlJSLogger::finalizeFunction()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger16finalizeFunctionEv(QQmlJSLogger *self) {
  self->finalizeFunction();
}

//  void QQmlJSLogger::printContext(const QQmlJS::SourceLocation &location)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger12printContextERKN6QQmlJS14SourceLocationE(
    QQmlJSLogger *self,
    const QQmlJS::SourceLocation *location) {
  self->printContext(*location);
}

//  void QQmlJSLogger::printFix(const QQmlJSFixSuggestion &fix)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger8printFixERK19QQmlJSFixSuggestion(
    QQmlJSLogger *self,
    const QQmlJSFixSuggestion *fix) {
  self->printFix(*fix);
}

//  void QQmlJSLogger::log(Message &&diagMsg, bool showContext, bool
//      showFileName)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger3logEO7Messagebb(
    QQmlJSLogger *self,
    Message *diagMsg,
    bool showContext,
    bool showFileName) {
  self->log(std::move(*diagMsg), showContext, showFileName);
}

//  void QQmlJSLogger::countMessage(const Message &message)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlJSLogger12countMessageERK7Message(
    QQmlJSLogger *self,
    const Message *message) {
  self->countMessage(*message);
}

//  a QList<QQmlJS::LoggerCategory> a ritual of QQmlJSLogger gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSLogger__QList_QQmlJS_LoggerCategory(
    QList<QQmlJS::LoggerCategory> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QQmlJSLogger::m_filePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QQmlJSLogger10m_filePath(QQmlJSLogger *self) {
  return new QString(self->m_filePath);
}

//  writes the data member QString QQmlJSLogger::m_filePath
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger10m_filePath(
    QQmlJSLogger *self,
    const QString *value) {
  self->m_filePath = *value;
}

//  reads the data member QString QQmlJSLogger::m_code
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QQmlJSLogger6m_code(QQmlJSLogger *self) {
  return new QString(self->m_code);
}

//  writes the data member QString QQmlJSLogger::m_code
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger6m_code(
    QQmlJSLogger *self,
    const QString *value) {
  self->m_code = *value;
}

//  reads the data member QList<Message> QQmlJSLogger::m_pendingMessages
extern "C" Q_DECL_EXPORT
QList<Message> *ritual_get_12QQmlJSLogger17m_pendingMessages(
    QQmlJSLogger *self) {
  return &self->m_pendingMessages;
}

//  writes the data member QList<Message> QQmlJSLogger::m_pendingMessages
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger17m_pendingMessages(
    QQmlJSLogger *self,
    const QList<Message> *value) {
  self->m_pendingMessages = *value;
}

//  reads the data member QList<Message>
//      QQmlJSLogger::m_currentFunctionMessages
extern "C" Q_DECL_EXPORT
QList<Message> *ritual_get_12QQmlJSLogger25m_currentFunctionMessages(
    QQmlJSLogger *self) {
  return &self->m_currentFunctionMessages;
}

//  writes the data member QList<Message>
//      QQmlJSLogger::m_currentFunctionMessages
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger25m_currentFunctionMessages(
    QQmlJSLogger *self,
    const QList<Message> *value) {
  self->m_currentFunctionMessages = *value;
}

//  reads the data member QList<Message> QQmlJSLogger::m_archivedMessages
extern "C" Q_DECL_EXPORT
QList<Message> *ritual_get_12QQmlJSLogger18m_archivedMessages(
    QQmlJSLogger *self) {
  return &self->m_archivedMessages;
}

//  writes the data member QList<Message> QQmlJSLogger::m_archivedMessages
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger18m_archivedMessages(
    QQmlJSLogger *self,
    const QList<Message> *value) {
  self->m_archivedMessages = *value;
}

//  reads the data member QString QQmlJSLogger::m_compileErrorPrefix
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QQmlJSLogger20m_compileErrorPrefix(
    QQmlJSLogger *self) {
  return new QString(self->m_compileErrorPrefix);
}

//  writes the data member QString QQmlJSLogger::m_compileErrorPrefix
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger20m_compileErrorPrefix(
    QQmlJSLogger *self,
    const QString *value) {
  self->m_compileErrorPrefix = *value;
}

//  reads the data member QString QQmlJSLogger::m_compileSkipPrefix
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QQmlJSLogger19m_compileSkipPrefix(QQmlJSLogger *self) {
  return new QString(self->m_compileSkipPrefix);
}

//  writes the data member QString QQmlJSLogger::m_compileSkipPrefix
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger19m_compileSkipPrefix(
    QQmlJSLogger *self,
    const QString *value) {
  self->m_compileSkipPrefix = *value;
}

//  reads the data member qsizetype QQmlJSLogger::m_numWarnings
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_12QQmlJSLogger13m_numWarnings(QQmlJSLogger *self) {
  return self->m_numWarnings;
}

//  writes the data member qsizetype QQmlJSLogger::m_numWarnings
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger13m_numWarnings(
    QQmlJSLogger *self,
    qsizetype value) {
  self->m_numWarnings = value;
}

//  reads the data member qsizetype QQmlJSLogger::m_numErrors
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_12QQmlJSLogger11m_numErrors(QQmlJSLogger *self) {
  return self->m_numErrors;
}

//  writes the data member qsizetype QQmlJSLogger::m_numErrors
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger11m_numErrors(
    QQmlJSLogger *self,
    qsizetype value) {
  self->m_numErrors = value;
}

//  reads the data member bool QQmlJSLogger::m_inTransaction
extern "C" Q_DECL_EXPORT
bool ritual_get_12QQmlJSLogger15m_inTransaction(QQmlJSLogger *self) {
  return self->m_inTransaction;
}

//  writes the data member bool QQmlJSLogger::m_inTransaction
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger15m_inTransaction(
    QQmlJSLogger *self,
    bool value) {
  self->m_inTransaction = value;
}

//  reads the data member bool QQmlJSLogger::m_hasCompileError
extern "C" Q_DECL_EXPORT
bool ritual_get_12QQmlJSLogger17m_hasCompileError(QQmlJSLogger *self) {
  return self->m_hasCompileError;
}

//  writes the data member bool QQmlJSLogger::m_hasCompileError
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger17m_hasCompileError(
    QQmlJSLogger *self,
    bool value) {
  self->m_hasCompileError = value;
}

//  reads the data member bool QQmlJSLogger::m_hasPendingCompileError
extern "C" Q_DECL_EXPORT
bool ritual_get_12QQmlJSLogger24m_hasPendingCompileError(
    QQmlJSLogger *self) {
  return self->m_hasPendingCompileError;
}

//  writes the data member bool QQmlJSLogger::m_hasPendingCompileError
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger24m_hasPendingCompileError(
    QQmlJSLogger *self,
    bool value) {
  self->m_hasPendingCompileError = value;
}

//  reads the data member bool QQmlJSLogger::m_hasCompileSkip
extern "C" Q_DECL_EXPORT
bool ritual_get_12QQmlJSLogger16m_hasCompileSkip(QQmlJSLogger *self) {
  return self->m_hasCompileSkip;
}

//  writes the data member bool QQmlJSLogger::m_hasCompileSkip
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger16m_hasCompileSkip(
    QQmlJSLogger *self,
    bool value) {
  self->m_hasCompileSkip = value;
}

//  reads the data member bool QQmlJSLogger::m_isDisabled
extern "C" Q_DECL_EXPORT
bool ritual_get_12QQmlJSLogger12m_isDisabled(QQmlJSLogger *self) {
  return self->m_isDisabled;
}

//  writes the data member bool QQmlJSLogger::m_isDisabled
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger12m_isDisabled(
    QQmlJSLogger *self,
    bool value) {
  self->m_isDisabled = value;
}

//  reads the data member bool QQmlJSLogger::m_manualFlush
extern "C" Q_DECL_EXPORT
bool ritual_get_12QQmlJSLogger13m_manualFlush(QQmlJSLogger *self) {
  return self->m_manualFlush;
}

//  writes the data member bool QQmlJSLogger::m_manualFlush
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger13m_manualFlush(
    QQmlJSLogger *self,
    bool value) {
  self->m_manualFlush = value;
}

//  reads the data member QQmlJS::WarningSeverity
//      QQmlJSLogger::m_compileErrorSeverity
extern "C" Q_DECL_EXPORT
QQmlJS::WarningSeverity ritual_get_12QQmlJSLogger22m_compileErrorSeverity(
    QQmlJSLogger *self) {
  return self->m_compileErrorSeverity;
}

//  writes the data member QQmlJS::WarningSeverity
//      QQmlJSLogger::m_compileErrorSeverity
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger22m_compileErrorSeverity(
    QQmlJSLogger *self,
    QQmlJS::WarningSeverity value) {
  self->m_compileErrorSeverity = value;
}

//  reads the data member QQmlJS::WarningSeverity
//      QQmlJSLogger::m_compileSkipSeverity
extern "C" Q_DECL_EXPORT
QQmlJS::WarningSeverity ritual_get_12QQmlJSLogger21m_compileSkipSeverity(
    QQmlJSLogger *self) {
  return self->m_compileSkipSeverity;
}

//  writes the data member QQmlJS::WarningSeverity
//      QQmlJSLogger::m_compileSkipSeverity
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlJSLogger21m_compileSkipSeverity(
    QQmlJSLogger *self,
    QQmlJS::WarningSeverity value) {
  self->m_compileSkipSeverity = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSLogger, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSLogger() {
  return new QMetaType(QMetaType::fromType<QQmlJSLogger>());
}
