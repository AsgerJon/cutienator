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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQmlJSImportVisitor::PendingPropertyType>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJSImportVisitor::PendingPropertyType> *ritual_list_make_QQmlJSImportVisitor__PendingPropertyType() {
  return new QList<QQmlJSImportVisitor::PendingPropertyType>();
}

//  void QList<QQmlJSImportVisitor::PendingPropertyType>::append(const
//      QQmlJSImportVisitor::PendingPropertyType &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJSImportVisitor__PendingPropertyType(
    QList<QQmlJSImportVisitor::PendingPropertyType> *self,
    const QQmlJSImportVisitor::PendingPropertyType *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJSImportVisitor::PendingPropertyType>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJSImportVisitor__PendingPropertyType(
    const QList<QQmlJSImportVisitor::PendingPropertyType> *self) {
  return self->size();
}

//  const QQmlJSImportVisitor::PendingPropertyType
//      &QList<QQmlJSImportVisitor::PendingPropertyType>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlJSImportVisitor::PendingPropertyType *ritual_list_at_QQmlJSImportVisitor__PendingPropertyType(
    const QList<QQmlJSImportVisitor::PendingPropertyType> *self,
    long long index) {
  return new QQmlJSImportVisitor::PendingPropertyType(self->at(index));
}

//  QList<QQmlJSImportVisitor::PendingPropertyType>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJSImportVisitor__PendingPropertyType(
    QList<QQmlJSImportVisitor::PendingPropertyType> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSImportVisitor::PendingPropertyType::~PendingPropertyType()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSImportVisitor19PendingPropertyTypeD1Ev(
    QQmlJSImportVisitor::PendingPropertyType *self) {
  delete self;
}
