//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectstructs_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRemoteObjectInternalTypes::EnumPair::~EnumPair()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRemoteObjectInternalTypes8EnumPairD1Ev(
    QRemoteObjectInternalTypes::EnumPair *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QRemoteObjectInternalTypes::EnumPair::EnumPair()
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::EnumPair *ritual_ZN26QRemoteObjectInternalTypes8EnumPairC1Ev() {
  return new QRemoteObjectInternalTypes::EnumPair();
}

//  QRemoteObjectInternalTypes::EnumPair::EnumPair(const
//      QRemoteObjectInternalTypes::EnumPair &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::EnumPair *ritual_ZN26QRemoteObjectInternalTypes8EnumPairC1ERKS0_(
    const QRemoteObjectInternalTypes::EnumPair *other) {
  return new QRemoteObjectInternalTypes::EnumPair(*other);
}

//  reads the data member QByteArray
//      QRemoteObjectInternalTypes::EnumPair::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QRemoteObjectInternalTypes8EnumPair4name(
    QRemoteObjectInternalTypes::EnumPair *self) {
  return &self->name;
}

//  writes the data member QByteArray
//      QRemoteObjectInternalTypes::EnumPair::name
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes8EnumPair4name(
    QRemoteObjectInternalTypes::EnumPair *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member int QRemoteObjectInternalTypes::EnumPair::value
extern "C" Q_DECL_EXPORT
int ritual_get_26QRemoteObjectInternalTypes8EnumPair5value(
    QRemoteObjectInternalTypes::EnumPair *self) {
  return self->value;
}

//  writes the data member int QRemoteObjectInternalTypes::EnumPair::value
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes8EnumPair5value(
    QRemoteObjectInternalTypes::EnumPair *self,
    int value) {
  self->value = value;
}

//  QList<QRemoteObjectInternalTypes::EnumPair>::QList()
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectInternalTypes::EnumPair> *ritual_list_make_QRemoteObjectInternalTypes__EnumPair() {
  return new QList<QRemoteObjectInternalTypes::EnumPair>();
}

//  void QList<QRemoteObjectInternalTypes::EnumPair>::append(const
//      QRemoteObjectInternalTypes::EnumPair &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRemoteObjectInternalTypes__EnumPair(
    QList<QRemoteObjectInternalTypes::EnumPair> *self,
    const QRemoteObjectInternalTypes::EnumPair *element) {
  self->append(*element);
}

//  qsizetype QList<QRemoteObjectInternalTypes::EnumPair>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRemoteObjectInternalTypes__EnumPair(
    const QList<QRemoteObjectInternalTypes::EnumPair> *self) {
  return self->size();
}

//  const QRemoteObjectInternalTypes::EnumPair
//      &QList<QRemoteObjectInternalTypes::EnumPair>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::EnumPair *ritual_list_at_QRemoteObjectInternalTypes__EnumPair(
    const QList<QRemoteObjectInternalTypes::EnumPair> *self,
    long long index) {
  return new QRemoteObjectInternalTypes::EnumPair(self->at(index));
}

//  QList<QRemoteObjectInternalTypes::EnumPair>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRemoteObjectInternalTypes__EnumPair(
    QList<QRemoteObjectInternalTypes::EnumPair> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRemoteObjectInternalTypes::EnumPair, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectInternalTypes_EnumPair() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectInternalTypes::EnumPair>());
}

//  the QMetaType of QList<QRemoteObjectInternalTypes::EnumPair>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRemoteObjectInternalTypes__EnumPair() {
  return new QMetaType(QMetaType::fromType<QList<QRemoteObjectInternalTypes::EnumPair>>());
}

//  the QMetaSequence of QList<QRemoteObjectInternalTypes::EnumPair>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRemoteObjectInternalTypes__EnumPair() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRemoteObjectInternalTypes::EnumPair>>());
}
