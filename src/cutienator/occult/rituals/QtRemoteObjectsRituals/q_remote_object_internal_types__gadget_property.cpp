//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectstructs_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRemoteObjectInternalTypes::GadgetProperty::~GadgetProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRemoteObjectInternalTypes14GadgetPropertyD1Ev(
    QRemoteObjectInternalTypes::GadgetProperty *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QRemoteObjectInternalTypes::GadgetProperty::GadgetProperty()
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::GadgetProperty *ritual_ZN26QRemoteObjectInternalTypes14GadgetPropertyC1Ev() {
  return new QRemoteObjectInternalTypes::GadgetProperty();
}

//  QRemoteObjectInternalTypes::GadgetProperty::GadgetProperty(const
//      QRemoteObjectInternalTypes::GadgetProperty &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::GadgetProperty *ritual_ZN26QRemoteObjectInternalTypes14GadgetPropertyC1ERKS0_(
    const QRemoteObjectInternalTypes::GadgetProperty *other) {
  return new QRemoteObjectInternalTypes::GadgetProperty(*other);
}

//  reads the data member QByteArray
//      QRemoteObjectInternalTypes::GadgetProperty::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QRemoteObjectInternalTypes14GadgetProperty4name(
    QRemoteObjectInternalTypes::GadgetProperty *self) {
  return &self->name;
}

//  writes the data member QByteArray
//      QRemoteObjectInternalTypes::GadgetProperty::name
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes14GadgetProperty4name(
    QRemoteObjectInternalTypes::GadgetProperty *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QByteArray
//      QRemoteObjectInternalTypes::GadgetProperty::type
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QRemoteObjectInternalTypes14GadgetProperty4type(
    QRemoteObjectInternalTypes::GadgetProperty *self) {
  return &self->type;
}

//  writes the data member QByteArray
//      QRemoteObjectInternalTypes::GadgetProperty::type
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes14GadgetProperty4type(
    QRemoteObjectInternalTypes::GadgetProperty *self,
    const QByteArray *value) {
  self->type = *value;
}

//  QList<QRemoteObjectInternalTypes::GadgetProperty>::QList()
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectInternalTypes::GadgetProperty> *ritual_list_make_QRemoteObjectInternalTypes__GadgetProperty() {
  return new QList<QRemoteObjectInternalTypes::GadgetProperty>();
}

//  void QList<QRemoteObjectInternalTypes::GadgetProperty>::append(const
//      QRemoteObjectInternalTypes::GadgetProperty &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRemoteObjectInternalTypes__GadgetProperty(
    QList<QRemoteObjectInternalTypes::GadgetProperty> *self,
    const QRemoteObjectInternalTypes::GadgetProperty *element) {
  self->append(*element);
}

//  qsizetype QList<QRemoteObjectInternalTypes::GadgetProperty>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRemoteObjectInternalTypes__GadgetProperty(
    const QList<QRemoteObjectInternalTypes::GadgetProperty> *self) {
  return self->size();
}

//  const QRemoteObjectInternalTypes::GadgetProperty
//      &QList<QRemoteObjectInternalTypes::GadgetProperty>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::GadgetProperty *ritual_list_at_QRemoteObjectInternalTypes__GadgetProperty(
    const QList<QRemoteObjectInternalTypes::GadgetProperty> *self,
    long long index) {
  return new QRemoteObjectInternalTypes::GadgetProperty(self->at(index));
}

//  QList<QRemoteObjectInternalTypes::GadgetProperty>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRemoteObjectInternalTypes__GadgetProperty(
    QList<QRemoteObjectInternalTypes::GadgetProperty> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRemoteObjectInternalTypes::GadgetProperty, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectInternalTypes_GadgetProperty() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectInternalTypes::GadgetProperty>());
}

//  the QMetaType of QList<QRemoteObjectInternalTypes::GadgetProperty>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRemoteObjectInternalTypes__GadgetProperty() {
  return new QMetaType(QMetaType::fromType<QList<QRemoteObjectInternalTypes::GadgetProperty>>());
}

//  the QMetaSequence of QList<QRemoteObjectInternalTypes::GadgetProperty>,
//      as QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRemoteObjectInternalTypes__GadgetProperty() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRemoteObjectInternalTypes::GadgetProperty>>());
}
