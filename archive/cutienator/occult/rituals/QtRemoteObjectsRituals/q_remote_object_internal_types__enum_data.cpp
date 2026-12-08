//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectstructs_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRemoteObjectInternalTypes::EnumData::~EnumData()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRemoteObjectInternalTypes8EnumDataD1Ev(
    QRemoteObjectInternalTypes::EnumData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QRemoteObjectInternalTypes::EnumData::EnumData()
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::EnumData *ritual_ZN26QRemoteObjectInternalTypes8EnumDataC1Ev() {
  return new QRemoteObjectInternalTypes::EnumData();
}

//  QRemoteObjectInternalTypes::EnumData::EnumData(const
//      QRemoteObjectInternalTypes::EnumData &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::EnumData *ritual_ZN26QRemoteObjectInternalTypes8EnumDataC1ERKS0_(
    const QRemoteObjectInternalTypes::EnumData *other) {
  return new QRemoteObjectInternalTypes::EnumData(*other);
}

//  reads the data member QByteArray
//      QRemoteObjectInternalTypes::EnumData::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QRemoteObjectInternalTypes8EnumData4name(
    QRemoteObjectInternalTypes::EnumData *self) {
  return &self->name;
}

//  writes the data member QByteArray
//      QRemoteObjectInternalTypes::EnumData::name
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes8EnumData4name(
    QRemoteObjectInternalTypes::EnumData *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member bool QRemoteObjectInternalTypes::EnumData::isFlag
extern "C" Q_DECL_EXPORT
bool ritual_get_26QRemoteObjectInternalTypes8EnumData6isFlag(
    QRemoteObjectInternalTypes::EnumData *self) {
  return self->isFlag;
}

//  writes the data member bool QRemoteObjectInternalTypes::EnumData::isFlag
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes8EnumData6isFlag(
    QRemoteObjectInternalTypes::EnumData *self,
    bool value) {
  self->isFlag = value;
}

//  reads the data member bool QRemoteObjectInternalTypes::EnumData::isScoped
extern "C" Q_DECL_EXPORT
bool ritual_get_26QRemoteObjectInternalTypes8EnumData8isScoped(
    QRemoteObjectInternalTypes::EnumData *self) {
  return self->isScoped;
}

//  writes the data member bool
//      QRemoteObjectInternalTypes::EnumData::isScoped
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes8EnumData8isScoped(
    QRemoteObjectInternalTypes::EnumData *self,
    bool value) {
  self->isScoped = value;
}

//  reads the data member quint32
//      QRemoteObjectInternalTypes::EnumData::keyCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_26QRemoteObjectInternalTypes8EnumData8keyCount(
    QRemoteObjectInternalTypes::EnumData *self) {
  return self->keyCount;
}

//  writes the data member quint32
//      QRemoteObjectInternalTypes::EnumData::keyCount
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes8EnumData8keyCount(
    QRemoteObjectInternalTypes::EnumData *self,
    quint32 value) {
  self->keyCount = value;
}

//  reads the data member quint32 QRemoteObjectInternalTypes::EnumData::size
extern "C" Q_DECL_EXPORT
quint32 ritual_get_26QRemoteObjectInternalTypes8EnumData4size(
    QRemoteObjectInternalTypes::EnumData *self) {
  return self->size;
}

//  writes the data member quint32 QRemoteObjectInternalTypes::EnumData::size
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes8EnumData4size(
    QRemoteObjectInternalTypes::EnumData *self,
    quint32 value) {
  self->size = value;
}

//  reads the data member QList<EnumPair>
//      QRemoteObjectInternalTypes::EnumData::values
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectInternalTypes::EnumPair> *ritual_get_26QRemoteObjectInternalTypes8EnumData6values(
    QRemoteObjectInternalTypes::EnumData *self) {
  return &self->values;
}

//  writes the data member QList<EnumPair>
//      QRemoteObjectInternalTypes::EnumData::values
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes8EnumData6values(
    QRemoteObjectInternalTypes::EnumData *self,
    const QList<QRemoteObjectInternalTypes::EnumPair> *value) {
  self->values = *value;
}

//  QList<QRemoteObjectInternalTypes::EnumData>::QList()
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectInternalTypes::EnumData> *ritual_list_make_QRemoteObjectInternalTypes__EnumData() {
  return new QList<QRemoteObjectInternalTypes::EnumData>();
}

//  void QList<QRemoteObjectInternalTypes::EnumData>::append(const
//      QRemoteObjectInternalTypes::EnumData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRemoteObjectInternalTypes__EnumData(
    QList<QRemoteObjectInternalTypes::EnumData> *self,
    const QRemoteObjectInternalTypes::EnumData *element) {
  self->append(*element);
}

//  qsizetype QList<QRemoteObjectInternalTypes::EnumData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRemoteObjectInternalTypes__EnumData(
    const QList<QRemoteObjectInternalTypes::EnumData> *self) {
  return self->size();
}

//  const QRemoteObjectInternalTypes::EnumData
//      &QList<QRemoteObjectInternalTypes::EnumData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::EnumData *ritual_list_at_QRemoteObjectInternalTypes__EnumData(
    const QList<QRemoteObjectInternalTypes::EnumData> *self,
    long long index) {
  return new QRemoteObjectInternalTypes::EnumData(self->at(index));
}

//  QList<QRemoteObjectInternalTypes::EnumData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRemoteObjectInternalTypes__EnumData(
    QList<QRemoteObjectInternalTypes::EnumData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRemoteObjectInternalTypes::EnumData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectInternalTypes_EnumData() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectInternalTypes::EnumData>());
}

//  the QMetaType of QList<QRemoteObjectInternalTypes::EnumData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRemoteObjectInternalTypes__EnumData() {
  return new QMetaType(QMetaType::fromType<QList<QRemoteObjectInternalTypes::EnumData>>());
}

//  the QMetaSequence of QList<QRemoteObjectInternalTypes::EnumData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRemoteObjectInternalTypes__EnumData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRemoteObjectInternalTypes::EnumData>>());
}
