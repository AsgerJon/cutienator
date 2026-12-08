//  Written by dev_tooling.RitualGenerator from the records of QtRemoteObject
//  s/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  RequestedData::~RequestedData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13RequestedDataD1Ev(RequestedData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtRemoteObjects/private/qremoteobjectabstractitemmodeltypes_p.h>
#include <QtCore/qlist.h>

//  RequestedData::RequestedData()
extern "C" Q_DECL_EXPORT
RequestedData *ritual_ZN13RequestedDataC1Ev() {
  return new RequestedData();
}

//  RequestedData::RequestedData(const RequestedData &other)
extern "C" Q_DECL_EXPORT
RequestedData *ritual_ZN13RequestedDataC1ERKS_(const RequestedData *other) {
  return new RequestedData(*other);
}

//  reads the data member QtPrivate::IndexList RequestedData::start
extern "C" Q_DECL_EXPORT
QList<QtPrivate::ModelIndex> *ritual_get_13RequestedData5start(
    RequestedData *self) {
  return &self->start;
}

//  writes the data member QtPrivate::IndexList RequestedData::start
extern "C" Q_DECL_EXPORT
void ritual_set_13RequestedData5start(
    RequestedData *self,
    const QList<QtPrivate::ModelIndex> *value) {
  self->start = *value;
}

//  reads the data member QtPrivate::IndexList RequestedData::end
extern "C" Q_DECL_EXPORT
QList<QtPrivate::ModelIndex> *ritual_get_13RequestedData3end(
    RequestedData *self) {
  return &self->end;
}

//  writes the data member QtPrivate::IndexList RequestedData::end
extern "C" Q_DECL_EXPORT
void ritual_set_13RequestedData3end(
    RequestedData *self,
    const QList<QtPrivate::ModelIndex> *value) {
  self->end = *value;
}

//  reads the data member QList<int> RequestedData::roles
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_13RequestedData5roles(RequestedData *self) {
  return &self->roles;
}

//  writes the data member QList<int> RequestedData::roles
extern "C" Q_DECL_EXPORT
void ritual_set_13RequestedData5roles(
    RequestedData *self,
    const QList<int> *value) {
  self->roles = *value;
}

//  QList<RequestedData>::QList()
extern "C" Q_DECL_EXPORT
QList<RequestedData> *ritual_list_make_RequestedData() {
  return new QList<RequestedData>();
}

//  void QList<RequestedData>::append(const RequestedData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_RequestedData(
    QList<RequestedData> *self,
    const RequestedData *element) {
  self->append(*element);
}

//  qsizetype QList<RequestedData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_RequestedData(const QList<RequestedData> *self) {
  return self->size();
}

//  const RequestedData &QList<RequestedData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
RequestedData *ritual_list_at_RequestedData(
    const QList<RequestedData> *self,
    long long index) {
  return new RequestedData(self->at(index));
}

//  QList<RequestedData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_RequestedData(QList<RequestedData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of RequestedData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_RequestedData() {
  return new QMetaType(QMetaType::fromType<RequestedData>());
}

//  the QMetaType of QList<RequestedData>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_RequestedData() {
  return new QMetaType(QMetaType::fromType<QList<RequestedData>>());
}

//  the QMetaSequence of QList<RequestedData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_RequestedData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<RequestedData>>());
}
