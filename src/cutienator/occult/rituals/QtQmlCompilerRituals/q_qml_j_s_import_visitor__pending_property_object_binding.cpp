//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsimportvisitor_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsimportvisitor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSImportVisitor::PendingPropertyObjectBinding::PendingPropertyObjectB
//      inding()
extern "C" Q_DECL_EXPORT
QQmlJSImportVisitor::PendingPropertyObjectBinding *ritual_ZN19QQmlJSImportVisitor28PendingPropertyObjectBindingC1Ev() {
  return new QQmlJSImportVisitor::PendingPropertyObjectBinding();
}

//  reads the data member QString
//      QQmlJSImportVisitor::PendingPropertyObjectBinding::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QQmlJSImportVisitor28PendingPropertyObjectBinding4name(
    QQmlJSImportVisitor::PendingPropertyObjectBinding *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      QQmlJSImportVisitor::PendingPropertyObjectBinding::name
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSImportVisitor28PendingPropertyObjectBinding4name(
    QQmlJSImportVisitor::PendingPropertyObjectBinding *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QQmlJS::SourceLocation
//      QQmlJSImportVisitor::PendingPropertyObjectBinding::location
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_19QQmlJSImportVisitor28PendingPropertyObjectBinding8location(
    QQmlJSImportVisitor::PendingPropertyObjectBinding *self) {
  return &self->location;
}

//  writes the data member QQmlJS::SourceLocation
//      QQmlJSImportVisitor::PendingPropertyObjectBinding::location
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSImportVisitor28PendingPropertyObjectBinding8location(
    QQmlJSImportVisitor::PendingPropertyObjectBinding *self,
    const QQmlJS::SourceLocation *value) {
  self->location = *value;
}

//  reads the data member bool
//      QQmlJSImportVisitor::PendingPropertyObjectBinding::onToken
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQmlJSImportVisitor28PendingPropertyObjectBinding7onToken(
    QQmlJSImportVisitor::PendingPropertyObjectBinding *self) {
  return self->onToken;
}

//  writes the data member bool
//      QQmlJSImportVisitor::PendingPropertyObjectBinding::onToken
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSImportVisitor28PendingPropertyObjectBinding7onToken(
    QQmlJSImportVisitor::PendingPropertyObjectBinding *self,
    bool value) {
  self->onToken = value;
}
