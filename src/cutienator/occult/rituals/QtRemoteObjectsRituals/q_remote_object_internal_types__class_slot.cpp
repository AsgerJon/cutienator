//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectstructs_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRemoteObjectInternalTypes::ClassSlot::~ClassSlot()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRemoteObjectInternalTypes9ClassSlotD1Ev(
    QRemoteObjectInternalTypes::ClassSlot *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QRemoteObjectInternalTypes::ClassSlot::ClassSlot()
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::ClassSlot *ritual_ZN26QRemoteObjectInternalTypes9ClassSlotC1Ev() {
  return new QRemoteObjectInternalTypes::ClassSlot();
}

//  QRemoteObjectInternalTypes::ClassSlot::ClassSlot(const
//      QRemoteObjectInternalTypes::ClassSlot &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::ClassSlot *ritual_ZN26QRemoteObjectInternalTypes9ClassSlotC1ERKS0_(
    const QRemoteObjectInternalTypes::ClassSlot *other) {
  return new QRemoteObjectInternalTypes::ClassSlot(*other);
}

//  reads the data member QByteArray
//      QRemoteObjectInternalTypes::ClassSlot::signature
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QRemoteObjectInternalTypes9ClassSlot9signature(
    QRemoteObjectInternalTypes::ClassSlot *self) {
  return &self->signature;
}

//  writes the data member QByteArray
//      QRemoteObjectInternalTypes::ClassSlot::signature
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes9ClassSlot9signature(
    QRemoteObjectInternalTypes::ClassSlot *self,
    const QByteArray *value) {
  self->signature = *value;
}

//  reads the data member QByteArray
//      QRemoteObjectInternalTypes::ClassSlot::returnType
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QRemoteObjectInternalTypes9ClassSlot10returnType(
    QRemoteObjectInternalTypes::ClassSlot *self) {
  return &self->returnType;
}

//  writes the data member QByteArray
//      QRemoteObjectInternalTypes::ClassSlot::returnType
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes9ClassSlot10returnType(
    QRemoteObjectInternalTypes::ClassSlot *self,
    const QByteArray *value) {
  self->returnType = *value;
}

//  reads the data member QByteArrayList
//      QRemoteObjectInternalTypes::ClassSlot::parameterNames
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_26QRemoteObjectInternalTypes9ClassSlot14parameterNames(
    QRemoteObjectInternalTypes::ClassSlot *self) {
  return &self->parameterNames;
}

//  writes the data member QByteArrayList
//      QRemoteObjectInternalTypes::ClassSlot::parameterNames
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes9ClassSlot14parameterNames(
    QRemoteObjectInternalTypes::ClassSlot *self,
    const QList<QByteArray> *value) {
  self->parameterNames = *value;
}

//  QList<QRemoteObjectInternalTypes::ClassSlot>::QList()
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectInternalTypes::ClassSlot> *ritual_list_make_QRemoteObjectInternalTypes__ClassSlot() {
  return new QList<QRemoteObjectInternalTypes::ClassSlot>();
}

//  void QList<QRemoteObjectInternalTypes::ClassSlot>::append(const
//      QRemoteObjectInternalTypes::ClassSlot &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRemoteObjectInternalTypes__ClassSlot(
    QList<QRemoteObjectInternalTypes::ClassSlot> *self,
    const QRemoteObjectInternalTypes::ClassSlot *element) {
  self->append(*element);
}

//  qsizetype QList<QRemoteObjectInternalTypes::ClassSlot>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRemoteObjectInternalTypes__ClassSlot(
    const QList<QRemoteObjectInternalTypes::ClassSlot> *self) {
  return self->size();
}

//  const QRemoteObjectInternalTypes::ClassSlot
//      &QList<QRemoteObjectInternalTypes::ClassSlot>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::ClassSlot *ritual_list_at_QRemoteObjectInternalTypes__ClassSlot(
    const QList<QRemoteObjectInternalTypes::ClassSlot> *self,
    long long index) {
  return new QRemoteObjectInternalTypes::ClassSlot(self->at(index));
}

//  QList<QRemoteObjectInternalTypes::ClassSlot>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRemoteObjectInternalTypes__ClassSlot(
    QList<QRemoteObjectInternalTypes::ClassSlot> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRemoteObjectInternalTypes::ClassSlot, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectInternalTypes_ClassSlot() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectInternalTypes::ClassSlot>());
}

//  the QMetaType of QList<QRemoteObjectInternalTypes::ClassSlot>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRemoteObjectInternalTypes__ClassSlot() {
  return new QMetaType(QMetaType::fromType<QList<QRemoteObjectInternalTypes::ClassSlot>>());
}

//  the QMetaSequence of QList<QRemoteObjectInternalTypes::ClassSlot>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRemoteObjectInternalTypes__ClassSlot() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRemoteObjectInternalTypes::ClassSlot>>());
}
