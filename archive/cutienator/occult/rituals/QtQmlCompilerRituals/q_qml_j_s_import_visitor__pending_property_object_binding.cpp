//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsimportvisitor_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsimportvisitor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljssourcelocation_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQmlJSImportVisitor::PendingPropertyObjectBinding>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJSImportVisitor::PendingPropertyObjectBinding> *ritual_list_make_QQmlJSImportVisitor__PendingPropertyObjectBinding() {
  return new QList<QQmlJSImportVisitor::PendingPropertyObjectBinding>();
}

//  void
//      QList<QQmlJSImportVisitor::PendingPropertyObjectBinding>::append(cons
//      t QQmlJSImportVisitor::PendingPropertyObjectBinding &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJSImportVisitor__PendingPropertyObjectBinding(
    QList<QQmlJSImportVisitor::PendingPropertyObjectBinding> *self,
    const QQmlJSImportVisitor::PendingPropertyObjectBinding *element) {
  self->append(*element);
}

//  qsizetype
//      QList<QQmlJSImportVisitor::PendingPropertyObjectBinding>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJSImportVisitor__PendingPropertyObjectBinding(
    const QList<QQmlJSImportVisitor::PendingPropertyObjectBinding> *self) {
  return self->size();
}

//  const QQmlJSImportVisitor::PendingPropertyObjectBinding
//      &QList<QQmlJSImportVisitor::PendingPropertyObjectBinding>::at(qsizety
//      pe i) const
extern "C" Q_DECL_EXPORT
QQmlJSImportVisitor::PendingPropertyObjectBinding *ritual_list_at_QQmlJSImportVisitor__PendingPropertyObjectBinding(
    const QList<QQmlJSImportVisitor::PendingPropertyObjectBinding> *self,
    long long index) {
  return new QQmlJSImportVisitor::PendingPropertyObjectBinding(self->at(index));
}

//  QList<QQmlJSImportVisitor::PendingPropertyObjectBinding>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJSImportVisitor__PendingPropertyObjectBinding(
    QList<QQmlJSImportVisitor::PendingPropertyObjectBinding> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSImportVisitor::PendingPropertyObjectBinding::~PendingPropertyObject
//      Binding()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSImportVisitor28PendingPropertyObjectBindingD1Ev(
    QQmlJSImportVisitor::PendingPropertyObjectBinding *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSImportVisitor::PendingPropertyObjectBinding, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSImportVisitor_PendingPropertyObjectBinding() {
  return new QMetaType(QMetaType::fromType<QQmlJSImportVisitor::PendingPropertyObjectBinding>());
}

//  the QMetaType of
//      QList<QQmlJSImportVisitor::PendingPropertyObjectBinding>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlJSImportVisitor__PendingPropertyObjectBinding() {
  return new QMetaType(QMetaType::fromType<QList<QQmlJSImportVisitor::PendingPropertyObjectBinding>>());
}

//  the QMetaSequence of
//      QList<QQmlJSImportVisitor::PendingPropertyObjectBinding>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlJSImportVisitor__PendingPropertyObjectBinding() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlJSImportVisitor::PendingPropertyObjectBinding>>());
}
