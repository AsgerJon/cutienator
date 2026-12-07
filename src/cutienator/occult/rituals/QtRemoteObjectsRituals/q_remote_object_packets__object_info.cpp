//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectpacket_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectpacket_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRemoteObjectPackets::ObjectInfo::~ObjectInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets10ObjectInfoD1Ev(
    QRemoteObjectPackets::ObjectInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QRemoteObjectPackets::ObjectInfo::ObjectInfo()
extern "C" Q_DECL_EXPORT
QRemoteObjectPackets::ObjectInfo *ritual_ZN20QRemoteObjectPackets10ObjectInfoC1Ev() {
  return new QRemoteObjectPackets::ObjectInfo();
}

//  QRemoteObjectPackets::ObjectInfo::ObjectInfo(const
//      QRemoteObjectPackets::ObjectInfo &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectPackets::ObjectInfo *ritual_ZN20QRemoteObjectPackets10ObjectInfoC1ERKS0_(
    const QRemoteObjectPackets::ObjectInfo *other) {
  return new QRemoteObjectPackets::ObjectInfo(*other);
}

//  reads the data member QString QRemoteObjectPackets::ObjectInfo::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QRemoteObjectPackets10ObjectInfo4name(
    QRemoteObjectPackets::ObjectInfo *self) {
  return new QString(self->name);
}

//  writes the data member QString QRemoteObjectPackets::ObjectInfo::name
extern "C" Q_DECL_EXPORT
void ritual_set_20QRemoteObjectPackets10ObjectInfo4name(
    QRemoteObjectPackets::ObjectInfo *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QRemoteObjectPackets::ObjectInfo::typeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QRemoteObjectPackets10ObjectInfo8typeName(
    QRemoteObjectPackets::ObjectInfo *self) {
  return new QString(self->typeName);
}

//  writes the data member QString QRemoteObjectPackets::ObjectInfo::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_20QRemoteObjectPackets10ObjectInfo8typeName(
    QRemoteObjectPackets::ObjectInfo *self,
    const QString *value) {
  self->typeName = *value;
}

//  reads the data member QByteArray
//      QRemoteObjectPackets::ObjectInfo::signature
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QRemoteObjectPackets10ObjectInfo9signature(
    QRemoteObjectPackets::ObjectInfo *self) {
  return &self->signature;
}

//  writes the data member QByteArray
//      QRemoteObjectPackets::ObjectInfo::signature
extern "C" Q_DECL_EXPORT
void ritual_set_20QRemoteObjectPackets10ObjectInfo9signature(
    QRemoteObjectPackets::ObjectInfo *self,
    const QByteArray *value) {
  self->signature = *value;
}

//  QList<QRemoteObjectPackets::ObjectInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectPackets::ObjectInfo> *ritual_list_make_QRemoteObjectPackets__ObjectInfo() {
  return new QList<QRemoteObjectPackets::ObjectInfo>();
}

//  void QList<QRemoteObjectPackets::ObjectInfo>::append(const
//      QRemoteObjectPackets::ObjectInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRemoteObjectPackets__ObjectInfo(
    QList<QRemoteObjectPackets::ObjectInfo> *self,
    const QRemoteObjectPackets::ObjectInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QRemoteObjectPackets::ObjectInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRemoteObjectPackets__ObjectInfo(
    const QList<QRemoteObjectPackets::ObjectInfo> *self) {
  return self->size();
}

//  const QRemoteObjectPackets::ObjectInfo
//      &QList<QRemoteObjectPackets::ObjectInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QRemoteObjectPackets::ObjectInfo *ritual_list_at_QRemoteObjectPackets__ObjectInfo(
    const QList<QRemoteObjectPackets::ObjectInfo> *self,
    long long index) {
  return new QRemoteObjectPackets::ObjectInfo(self->at(index));
}

//  QList<QRemoteObjectPackets::ObjectInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRemoteObjectPackets__ObjectInfo(
    QList<QRemoteObjectPackets::ObjectInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRemoteObjectPackets::ObjectInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectPackets_ObjectInfo() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectPackets::ObjectInfo>());
}

//  the QMetaType of QList<QRemoteObjectPackets::ObjectInfo>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRemoteObjectPackets__ObjectInfo() {
  return new QMetaType(QMetaType::fromType<QList<QRemoteObjectPackets::ObjectInfo>>());
}

//  the QMetaSequence of QList<QRemoteObjectPackets::ObjectInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRemoteObjectPackets__ObjectInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRemoteObjectPackets::ObjectInfo>>());
}
