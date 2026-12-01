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

//  QQmlJSImportVisitor::PendingPropertyType::PendingPropertyType()
extern "C" Q_DECL_EXPORT
QQmlJSImportVisitor::PendingPropertyType *ritual_ZN19QQmlJSImportVisitor19PendingPropertyTypeC1Ev() {
  return new QQmlJSImportVisitor::PendingPropertyType();
}

//  reads the data member QString
//      QQmlJSImportVisitor::PendingPropertyType::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QQmlJSImportVisitor19PendingPropertyType4name(
    QQmlJSImportVisitor::PendingPropertyType *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      QQmlJSImportVisitor::PendingPropertyType::name
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSImportVisitor19PendingPropertyType4name(
    QQmlJSImportVisitor::PendingPropertyType *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QQmlJS::SourceLocation
//      QQmlJSImportVisitor::PendingPropertyType::location
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_19QQmlJSImportVisitor19PendingPropertyType8location(
    QQmlJSImportVisitor::PendingPropertyType *self) {
  return &self->location;
}

//  writes the data member QQmlJS::SourceLocation
//      QQmlJSImportVisitor::PendingPropertyType::location
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSImportVisitor19PendingPropertyType8location(
    QQmlJSImportVisitor::PendingPropertyType *self,
    const QQmlJS::SourceLocation *value) {
  self->location = *value;
}
