//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsimportvisitor_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsimportvisitor_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations> *ritual_list_make_QQmlJSImportVisitor__PendingMethodTypeAnnotations() {
  return new QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations>();
}

//  void
//      QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations>::append(cons
//      t QQmlJSImportVisitor::PendingMethodTypeAnnotations &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJSImportVisitor__PendingMethodTypeAnnotations(
    QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations> *self,
    const QQmlJSImportVisitor::PendingMethodTypeAnnotations *element) {
  self->append(*element);
}

//  qsizetype
//      QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJSImportVisitor__PendingMethodTypeAnnotations(
    const QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations> *self) {
  return self->size();
}

//  const QQmlJSImportVisitor::PendingMethodTypeAnnotations
//      &QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations>::at(qsizety
//      pe i) const
extern "C" Q_DECL_EXPORT
QQmlJSImportVisitor::PendingMethodTypeAnnotations *ritual_list_at_QQmlJSImportVisitor__PendingMethodTypeAnnotations(
    const QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations> *self,
    long long index) {
  return new QQmlJSImportVisitor::PendingMethodTypeAnnotations(self->at(index));
}

//  QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJSImportVisitor__PendingMethodTypeAnnotations(
    QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSImportVisitor::PendingMethodTypeAnnotations::~PendingMethodTypeAnno
//      tations()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSImportVisitor28PendingMethodTypeAnnotationsD1Ev(
    QQmlJSImportVisitor::PendingMethodTypeAnnotations *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSImportVisitor::PendingMethodTypeAnnotations, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSImportVisitor_PendingMethodTypeAnnotations() {
  return new QMetaType(QMetaType::fromType<QQmlJSImportVisitor::PendingMethodTypeAnnotations>());
}

//  the QMetaType of
//      QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlJSImportVisitor__PendingMethodTypeAnnotations() {
  return new QMetaType(QMetaType::fromType<QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations>>());
}

//  the QMetaSequence of
//      QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlJSImportVisitor__PendingMethodTypeAnnotations() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations>>());
}
