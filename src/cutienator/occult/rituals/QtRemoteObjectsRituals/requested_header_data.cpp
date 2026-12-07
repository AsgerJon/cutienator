//  Written by dev_tooling.RitualGenerator from the records of QtRemoteObject
//  s/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  RequestedHeaderData::~RequestedHeaderData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19RequestedHeaderDataD1Ev(RequestedHeaderData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  RequestedHeaderData::RequestedHeaderData()
extern "C" Q_DECL_EXPORT
RequestedHeaderData *ritual_ZN19RequestedHeaderDataC1Ev() {
  return new RequestedHeaderData();
}

//  RequestedHeaderData::RequestedHeaderData(const RequestedHeaderData
//      &other)
extern "C" Q_DECL_EXPORT
RequestedHeaderData *ritual_ZN19RequestedHeaderDataC1ERKS_(
    const RequestedHeaderData *other) {
  return new RequestedHeaderData(*other);
}

//  reads the data member int RequestedHeaderData::role
extern "C" Q_DECL_EXPORT
int ritual_get_19RequestedHeaderData4role(RequestedHeaderData *self) {
  return self->role;
}

//  writes the data member int RequestedHeaderData::role
extern "C" Q_DECL_EXPORT
void ritual_set_19RequestedHeaderData4role(
    RequestedHeaderData *self,
    int value) {
  self->role = value;
}

//  reads the data member int RequestedHeaderData::section
extern "C" Q_DECL_EXPORT
int ritual_get_19RequestedHeaderData7section(RequestedHeaderData *self) {
  return self->section;
}

//  writes the data member int RequestedHeaderData::section
extern "C" Q_DECL_EXPORT
void ritual_set_19RequestedHeaderData7section(
    RequestedHeaderData *self,
    int value) {
  self->section = value;
}

//  reads the data member Qt::Orientation RequestedHeaderData::orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_19RequestedHeaderData11orientation(
    RequestedHeaderData *self) {
  return self->orientation;
}

//  writes the data member Qt::Orientation RequestedHeaderData::orientation
extern "C" Q_DECL_EXPORT
void ritual_set_19RequestedHeaderData11orientation(
    RequestedHeaderData *self,
    Qt::Orientation value) {
  self->orientation = value;
}

//  QList<RequestedHeaderData>::QList()
extern "C" Q_DECL_EXPORT
QList<RequestedHeaderData> *ritual_list_make_RequestedHeaderData() {
  return new QList<RequestedHeaderData>();
}

//  void QList<RequestedHeaderData>::append(const RequestedHeaderData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_RequestedHeaderData(
    QList<RequestedHeaderData> *self,
    const RequestedHeaderData *element) {
  self->append(*element);
}

//  qsizetype QList<RequestedHeaderData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_RequestedHeaderData(
    const QList<RequestedHeaderData> *self) {
  return self->size();
}

//  const RequestedHeaderData &QList<RequestedHeaderData>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
RequestedHeaderData *ritual_list_at_RequestedHeaderData(
    const QList<RequestedHeaderData> *self,
    long long index) {
  return new RequestedHeaderData(self->at(index));
}

//  QList<RequestedHeaderData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_RequestedHeaderData(QList<RequestedHeaderData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of RequestedHeaderData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_RequestedHeaderData() {
  return new QMetaType(QMetaType::fromType<RequestedHeaderData>());
}

//  the QMetaType of QList<RequestedHeaderData>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_RequestedHeaderData() {
  return new QMetaType(QMetaType::fromType<QList<RequestedHeaderData>>());
}

//  the QMetaSequence of QList<RequestedHeaderData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_RequestedHeaderData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<RequestedHeaderData>>());
}
