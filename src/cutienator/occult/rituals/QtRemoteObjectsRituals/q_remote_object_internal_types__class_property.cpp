//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectstructs_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRemoteObjectInternalTypes::ClassProperty::~ClassProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRemoteObjectInternalTypes13ClassPropertyD1Ev(
    QRemoteObjectInternalTypes::ClassProperty *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QRemoteObjectInternalTypes::ClassProperty::ClassProperty()
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::ClassProperty *ritual_ZN26QRemoteObjectInternalTypes13ClassPropertyC1Ev() {
  return new QRemoteObjectInternalTypes::ClassProperty();
}

//  QRemoteObjectInternalTypes::ClassProperty::ClassProperty(const
//      QRemoteObjectInternalTypes::ClassProperty &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::ClassProperty *ritual_ZN26QRemoteObjectInternalTypes13ClassPropertyC1ERKS0_(
    const QRemoteObjectInternalTypes::ClassProperty *other) {
  return new QRemoteObjectInternalTypes::ClassProperty(*other);
}

//  reads the data member QByteArray
//      QRemoteObjectInternalTypes::ClassProperty::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QRemoteObjectInternalTypes13ClassProperty4name(
    QRemoteObjectInternalTypes::ClassProperty *self) {
  return &self->name;
}

//  writes the data member QByteArray
//      QRemoteObjectInternalTypes::ClassProperty::name
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes13ClassProperty4name(
    QRemoteObjectInternalTypes::ClassProperty *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QByteArray
//      QRemoteObjectInternalTypes::ClassProperty::typeName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QRemoteObjectInternalTypes13ClassProperty8typeName(
    QRemoteObjectInternalTypes::ClassProperty *self) {
  return &self->typeName;
}

//  writes the data member QByteArray
//      QRemoteObjectInternalTypes::ClassProperty::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes13ClassProperty8typeName(
    QRemoteObjectInternalTypes::ClassProperty *self,
    const QByteArray *value) {
  self->typeName = *value;
}

//  reads the data member QByteArray
//      QRemoteObjectInternalTypes::ClassProperty::signalName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QRemoteObjectInternalTypes13ClassProperty10signalName(
    QRemoteObjectInternalTypes::ClassProperty *self) {
  return &self->signalName;
}

//  writes the data member QByteArray
//      QRemoteObjectInternalTypes::ClassProperty::signalName
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes13ClassProperty10signalName(
    QRemoteObjectInternalTypes::ClassProperty *self,
    const QByteArray *value) {
  self->signalName = *value;
}

//  reads the data member bool
//      QRemoteObjectInternalTypes::ClassProperty::isWritable
extern "C" Q_DECL_EXPORT
bool ritual_get_26QRemoteObjectInternalTypes13ClassProperty10isWritable(
    QRemoteObjectInternalTypes::ClassProperty *self) {
  return self->isWritable;
}

//  writes the data member bool
//      QRemoteObjectInternalTypes::ClassProperty::isWritable
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes13ClassProperty10isWritable(
    QRemoteObjectInternalTypes::ClassProperty *self,
    bool value) {
  self->isWritable = value;
}

//  QList<QRemoteObjectInternalTypes::ClassProperty>::QList()
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectInternalTypes::ClassProperty> *ritual_list_make_QRemoteObjectInternalTypes__ClassProperty() {
  return new QList<QRemoteObjectInternalTypes::ClassProperty>();
}

//  void QList<QRemoteObjectInternalTypes::ClassProperty>::append(const
//      QRemoteObjectInternalTypes::ClassProperty &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRemoteObjectInternalTypes__ClassProperty(
    QList<QRemoteObjectInternalTypes::ClassProperty> *self,
    const QRemoteObjectInternalTypes::ClassProperty *element) {
  self->append(*element);
}

//  qsizetype QList<QRemoteObjectInternalTypes::ClassProperty>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRemoteObjectInternalTypes__ClassProperty(
    const QList<QRemoteObjectInternalTypes::ClassProperty> *self) {
  return self->size();
}

//  const QRemoteObjectInternalTypes::ClassProperty
//      &QList<QRemoteObjectInternalTypes::ClassProperty>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::ClassProperty *ritual_list_at_QRemoteObjectInternalTypes__ClassProperty(
    const QList<QRemoteObjectInternalTypes::ClassProperty> *self,
    long long index) {
  return new QRemoteObjectInternalTypes::ClassProperty(self->at(index));
}

//  QList<QRemoteObjectInternalTypes::ClassProperty>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRemoteObjectInternalTypes__ClassProperty(
    QList<QRemoteObjectInternalTypes::ClassProperty> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRemoteObjectInternalTypes::ClassProperty, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectInternalTypes_ClassProperty() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectInternalTypes::ClassProperty>());
}

//  the QMetaType of QList<QRemoteObjectInternalTypes::ClassProperty>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRemoteObjectInternalTypes__ClassProperty() {
  return new QMetaType(QMetaType::fromType<QList<QRemoteObjectInternalTypes::ClassProperty>>());
}

//  the QMetaSequence of QList<QRemoteObjectInternalTypes::ClassProperty>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRemoteObjectInternalTypes__ClassProperty() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRemoteObjectInternalTypes::ClassProperty>>());
}
