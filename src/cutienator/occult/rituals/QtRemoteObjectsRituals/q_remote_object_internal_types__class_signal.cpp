//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectstructs_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRemoteObjectInternalTypes::ClassSignal::~ClassSignal()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRemoteObjectInternalTypes11ClassSignalD1Ev(
    QRemoteObjectInternalTypes::ClassSignal *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QRemoteObjectInternalTypes::ClassSignal::ClassSignal()
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::ClassSignal *ritual_ZN26QRemoteObjectInternalTypes11ClassSignalC1Ev() {
  return new QRemoteObjectInternalTypes::ClassSignal();
}

//  QRemoteObjectInternalTypes::ClassSignal::ClassSignal(const
//      QRemoteObjectInternalTypes::ClassSignal &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::ClassSignal *ritual_ZN26QRemoteObjectInternalTypes11ClassSignalC1ERKS0_(
    const QRemoteObjectInternalTypes::ClassSignal *other) {
  return new QRemoteObjectInternalTypes::ClassSignal(*other);
}

//  reads the data member QByteArray
//      QRemoteObjectInternalTypes::ClassSignal::signature
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QRemoteObjectInternalTypes11ClassSignal9signature(
    QRemoteObjectInternalTypes::ClassSignal *self) {
  return &self->signature;
}

//  writes the data member QByteArray
//      QRemoteObjectInternalTypes::ClassSignal::signature
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes11ClassSignal9signature(
    QRemoteObjectInternalTypes::ClassSignal *self,
    const QByteArray *value) {
  self->signature = *value;
}

//  reads the data member QByteArrayList
//      QRemoteObjectInternalTypes::ClassSignal::parameterNames
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_26QRemoteObjectInternalTypes11ClassSignal14parameterNames(
    QRemoteObjectInternalTypes::ClassSignal *self) {
  return &self->parameterNames;
}

//  writes the data member QByteArrayList
//      QRemoteObjectInternalTypes::ClassSignal::parameterNames
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes11ClassSignal14parameterNames(
    QRemoteObjectInternalTypes::ClassSignal *self,
    const QList<QByteArray> *value) {
  self->parameterNames = *value;
}

//  QList<QRemoteObjectInternalTypes::ClassSignal>::QList()
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectInternalTypes::ClassSignal> *ritual_list_make_QRemoteObjectInternalTypes__ClassSignal() {
  return new QList<QRemoteObjectInternalTypes::ClassSignal>();
}

//  void QList<QRemoteObjectInternalTypes::ClassSignal>::append(const
//      QRemoteObjectInternalTypes::ClassSignal &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRemoteObjectInternalTypes__ClassSignal(
    QList<QRemoteObjectInternalTypes::ClassSignal> *self,
    const QRemoteObjectInternalTypes::ClassSignal *element) {
  self->append(*element);
}

//  qsizetype QList<QRemoteObjectInternalTypes::ClassSignal>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRemoteObjectInternalTypes__ClassSignal(
    const QList<QRemoteObjectInternalTypes::ClassSignal> *self) {
  return self->size();
}

//  const QRemoteObjectInternalTypes::ClassSignal
//      &QList<QRemoteObjectInternalTypes::ClassSignal>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::ClassSignal *ritual_list_at_QRemoteObjectInternalTypes__ClassSignal(
    const QList<QRemoteObjectInternalTypes::ClassSignal> *self,
    long long index) {
  return new QRemoteObjectInternalTypes::ClassSignal(self->at(index));
}

//  QList<QRemoteObjectInternalTypes::ClassSignal>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRemoteObjectInternalTypes__ClassSignal(
    QList<QRemoteObjectInternalTypes::ClassSignal> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRemoteObjectInternalTypes::ClassSignal, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectInternalTypes_ClassSignal() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectInternalTypes::ClassSignal>());
}

//  the QMetaType of QList<QRemoteObjectInternalTypes::ClassSignal>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRemoteObjectInternalTypes__ClassSignal() {
  return new QMetaType(QMetaType::fromType<QList<QRemoteObjectInternalTypes::ClassSignal>>());
}

//  the QMetaSequence of QList<QRemoteObjectInternalTypes::ClassSignal>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRemoteObjectInternalTypes__ClassSignal() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRemoteObjectInternalTypes::ClassSignal>>());
}
