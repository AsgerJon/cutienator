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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQmlJSImportVisitor::RequiredProperty>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJSImportVisitor::RequiredProperty> *ritual_list_make_QQmlJSImportVisitor__RequiredProperty() {
  return new QList<QQmlJSImportVisitor::RequiredProperty>();
}

//  void QList<QQmlJSImportVisitor::RequiredProperty>::append(const
//      QQmlJSImportVisitor::RequiredProperty &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJSImportVisitor__RequiredProperty(
    QList<QQmlJSImportVisitor::RequiredProperty> *self,
    const QQmlJSImportVisitor::RequiredProperty *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJSImportVisitor::RequiredProperty>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJSImportVisitor__RequiredProperty(
    const QList<QQmlJSImportVisitor::RequiredProperty> *self) {
  return self->size();
}

//  const QQmlJSImportVisitor::RequiredProperty
//      &QList<QQmlJSImportVisitor::RequiredProperty>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlJSImportVisitor::RequiredProperty *ritual_list_at_QQmlJSImportVisitor__RequiredProperty(
    const QList<QQmlJSImportVisitor::RequiredProperty> *self,
    long long index) {
  return new QQmlJSImportVisitor::RequiredProperty(self->at(index));
}

//  QList<QQmlJSImportVisitor::RequiredProperty>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJSImportVisitor__RequiredProperty(
    QList<QQmlJSImportVisitor::RequiredProperty> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSImportVisitor::RequiredProperty::~RequiredProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSImportVisitor16RequiredPropertyD1Ev(
    QQmlJSImportVisitor::RequiredProperty *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSImportVisitor::RequiredProperty, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSImportVisitor_RequiredProperty() {
  return new QMetaType(QMetaType::fromType<QQmlJSImportVisitor::RequiredProperty>());
}

//  the QMetaType of QList<QQmlJSImportVisitor::RequiredProperty>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlJSImportVisitor__RequiredProperty() {
  return new QMetaType(QMetaType::fromType<QList<QQmlJSImportVisitor::RequiredProperty>>());
}

//  the QMetaSequence of QList<QQmlJSImportVisitor::RequiredProperty>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlJSImportVisitor__RequiredProperty() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlJSImportVisitor::RequiredProperty>>());
}
