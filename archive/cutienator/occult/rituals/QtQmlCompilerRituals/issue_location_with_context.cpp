//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljslogger_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljslogger_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  IssueLocationWithContext::IssueLocationWithContext(QStringView code,
//      const QQmlJS::SourceLocation &location)
extern "C" Q_DECL_EXPORT
IssueLocationWithContext *ritual_ZN24IssueLocationWithContextC1E11QStringViewRKN6QQmlJS14SourceLocationE(
    const QString *code,
    const QQmlJS::SourceLocation *location) {
  return new IssueLocationWithContext(QStringView(*code), *location);
}

//  QStringView IssueLocationWithContext::beforeText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK24IssueLocationWithContext10beforeTextEv(
    const IssueLocationWithContext *self) {
  return new QString(self->beforeText().toString());
}

//  QStringView IssueLocationWithContext::issueText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK24IssueLocationWithContext9issueTextEv(
    const IssueLocationWithContext *self) {
  return new QString(self->issueText().toString());
}

//  QStringView IssueLocationWithContext::afterText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK24IssueLocationWithContext9afterTextEv(
    const IssueLocationWithContext *self) {
  return new QString(self->afterText().toString());
}

//  IssueLocationWithContext::~IssueLocationWithContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN24IssueLocationWithContextD1Ev(
    IssueLocationWithContext *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  IssueLocationWithContext::IssueLocationWithContext(const
//      IssueLocationWithContext &other)
extern "C" Q_DECL_EXPORT
IssueLocationWithContext *ritual_ZN24IssueLocationWithContextC1ERKS_(
    const IssueLocationWithContext *other) {
  return new IssueLocationWithContext(*other);
}

//  reads the data member QStringView IssueLocationWithContext::m_beforeText
extern "C" Q_DECL_EXPORT
QString *ritual_get_24IssueLocationWithContext12m_beforeText(
    IssueLocationWithContext *self) {
  return new QString(self->m_beforeText.toString());
}

//  writes the data member QStringView IssueLocationWithContext::m_beforeText
extern "C" Q_DECL_EXPORT
void ritual_set_24IssueLocationWithContext12m_beforeText(
    IssueLocationWithContext *self,
    const QString *value) {
  self->m_beforeText = QStringView(*value);
}

//  reads the data member QStringView IssueLocationWithContext::m_issueText
extern "C" Q_DECL_EXPORT
QString *ritual_get_24IssueLocationWithContext11m_issueText(
    IssueLocationWithContext *self) {
  return new QString(self->m_issueText.toString());
}

//  writes the data member QStringView IssueLocationWithContext::m_issueText
extern "C" Q_DECL_EXPORT
void ritual_set_24IssueLocationWithContext11m_issueText(
    IssueLocationWithContext *self,
    const QString *value) {
  self->m_issueText = QStringView(*value);
}

//  reads the data member QStringView IssueLocationWithContext::m_afterText
extern "C" Q_DECL_EXPORT
QString *ritual_get_24IssueLocationWithContext11m_afterText(
    IssueLocationWithContext *self) {
  return new QString(self->m_afterText.toString());
}

//  writes the data member QStringView IssueLocationWithContext::m_afterText
extern "C" Q_DECL_EXPORT
void ritual_set_24IssueLocationWithContext11m_afterText(
    IssueLocationWithContext *self,
    const QString *value) {
  self->m_afterText = QStringView(*value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of IssueLocationWithContext, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_IssueLocationWithContext() {
  return new QMetaType(QMetaType::fromType<IssueLocationWithContext>());
}
