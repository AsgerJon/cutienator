//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompiler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljscompiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljsdiagnosticmessage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlJSCompileError::print()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSCompileError5printEv(QQmlJSCompileError *self) {
  self->print();
}

//  QQmlJSCompileError QQmlJSCompileError::augment(const QString
//      &contextErrorMessage) const
extern "C" Q_DECL_EXPORT
QQmlJSCompileError *ritual_ZNK18QQmlJSCompileError7augmentERK7QString(
    const QQmlJSCompileError *self,
    const QString *contextErrorMessage) {
  return new QQmlJSCompileError(self->augment(*contextErrorMessage));
}

//  void QQmlJSCompileError::appendDiagnostics(const QString &inputFileName,
//      const QList<QQmlJS::DiagnosticMessage> &diagnostics)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSCompileError17appendDiagnosticsERK7QStringRK5QListIN6QQmlJS17DiagnosticMessageEE(
    QQmlJSCompileError *self,
    const QString *inputFileName,
    const QList<QQmlJS::DiagnosticMessage> *diagnostics) {
  self->appendDiagnostics(*inputFileName, *diagnostics);
}

//  void QQmlJSCompileError::appendDiagnostic(const QString &inputFileName,
//      const QQmlJS::DiagnosticMessage &diagnostic)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSCompileError16appendDiagnosticERK7QStringRKN6QQmlJS17DiagnosticMessageE(
    QQmlJSCompileError *self,
    const QString *inputFileName,
    const QQmlJS::DiagnosticMessage *diagnostic) {
  self->appendDiagnostic(*inputFileName, *diagnostic);
}

//  QQmlJSCompileError::~QQmlJSCompileError()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSCompileErrorD1Ev(QQmlJSCompileError *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJSCompileError::QQmlJSCompileError()
extern "C" Q_DECL_EXPORT
QQmlJSCompileError *ritual_ZN18QQmlJSCompileErrorC1Ev() {
  return new QQmlJSCompileError();
}

//  QQmlJSCompileError::QQmlJSCompileError(const QQmlJSCompileError &other)
extern "C" Q_DECL_EXPORT
QQmlJSCompileError *ritual_ZN18QQmlJSCompileErrorC1ERKS_(
    const QQmlJSCompileError *other) {
  return new QQmlJSCompileError(*other);
}

//  reads the data member QString QQmlJSCompileError::message
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlJSCompileError7message(QQmlJSCompileError *self) {
  return new QString(self->message);
}

//  writes the data member QString QQmlJSCompileError::message
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSCompileError7message(
    QQmlJSCompileError *self,
    const QString *value) {
  self->message = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSCompileError, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSCompileError() {
  return new QMetaType(QMetaType::fromType<QQmlJSCompileError>());
}
