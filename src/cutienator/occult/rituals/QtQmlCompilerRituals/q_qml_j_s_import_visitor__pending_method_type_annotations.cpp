//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsimportvisitor_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsimportvisitor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QQmlJSImportVisitor::PendingMethodTypeAnnotations::PendingMethodTypeAnnot
//      ations()
extern "C" Q_DECL_EXPORT
QQmlJSImportVisitor::PendingMethodTypeAnnotations *ritual_ZN19QQmlJSImportVisitor28PendingMethodTypeAnnotationsC1Ev() {
  return new QQmlJSImportVisitor::PendingMethodTypeAnnotations();
}

//  reads the data member QString
//      QQmlJSImportVisitor::PendingMethodTypeAnnotations::methodName
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QQmlJSImportVisitor28PendingMethodTypeAnnotations10methodName(
    QQmlJSImportVisitor::PendingMethodTypeAnnotations *self) {
  return new QString(self->methodName);
}

//  writes the data member QString
//      QQmlJSImportVisitor::PendingMethodTypeAnnotations::methodName
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSImportVisitor28PendingMethodTypeAnnotations10methodName(
    QQmlJSImportVisitor::PendingMethodTypeAnnotations *self,
    const QString *value) {
  self->methodName = *value;
}
