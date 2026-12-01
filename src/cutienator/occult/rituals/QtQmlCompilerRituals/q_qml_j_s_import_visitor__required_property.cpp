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

//  QQmlJSImportVisitor::RequiredProperty::RequiredProperty()
extern "C" Q_DECL_EXPORT
QQmlJSImportVisitor::RequiredProperty *ritual_ZN19QQmlJSImportVisitor16RequiredPropertyC1Ev() {
  return new QQmlJSImportVisitor::RequiredProperty();
}

//  reads the data member QString QQmlJSImportVisitor::RequiredProperty::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QQmlJSImportVisitor16RequiredProperty4name(
    QQmlJSImportVisitor::RequiredProperty *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      QQmlJSImportVisitor::RequiredProperty::name
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSImportVisitor16RequiredProperty4name(
    QQmlJSImportVisitor::RequiredProperty *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QQmlJS::SourceLocation
//      QQmlJSImportVisitor::RequiredProperty::location
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_19QQmlJSImportVisitor16RequiredProperty8location(
    QQmlJSImportVisitor::RequiredProperty *self) {
  return &self->location;
}

//  writes the data member QQmlJS::SourceLocation
//      QQmlJSImportVisitor::RequiredProperty::location
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSImportVisitor16RequiredProperty8location(
    QQmlJSImportVisitor::RequiredProperty *self,
    const QQmlJS::SourceLocation *value) {
  self->location = *value;
}
