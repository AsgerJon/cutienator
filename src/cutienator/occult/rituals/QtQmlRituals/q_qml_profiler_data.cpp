//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlprofiler_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlprofiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QQmlProfilerData::QQmlProfilerData(qint64 time, int messageType,
//      RangeType detailType, quintptr locationId)
extern "C" Q_DECL_EXPORT
QQmlProfilerData *ritual_ZN16QQmlProfilerDataC1ExiN23QQmlProfilerDefinitions9RangeTypeEy(
    qint64 time,
    int messageType,
    QQmlProfilerDefinitions::RangeType detailType,
    quintptr locationId) {
  return new QQmlProfilerData(time, messageType, detailType, locationId);
}

//  QQmlProfilerData::~QQmlProfilerData()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlProfilerDataD1Ev(QQmlProfilerData *self) {
  delete self;
}

//  QList<QQmlProfilerData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlProfilerData> *ritual_list_make_QQmlProfilerData() {
  return new QList<QQmlProfilerData>();
}

//  void QList<QQmlProfilerData>::append(const QQmlProfilerData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlProfilerData(
    QList<QQmlProfilerData> *self,
    const QQmlProfilerData *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlProfilerData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlProfilerData(
    const QList<QQmlProfilerData> *self) {
  return self->size();
}

//  const QQmlProfilerData &QList<QQmlProfilerData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlProfilerData *ritual_list_at_QQmlProfilerData(
    const QList<QQmlProfilerData> *self,
    long long index) {
  return new QQmlProfilerData(self->at(index));
}

//  QList<QQmlProfilerData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlProfilerData(QList<QQmlProfilerData> *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))

//  QQmlProfilerData::QQmlProfilerData(const QQmlProfilerData &other)
extern "C" Q_DECL_EXPORT
QQmlProfilerData *ritual_ZN16QQmlProfilerDataC1ERKS_(
    const QQmlProfilerData *other) {
  return new QQmlProfilerData(*other);
}

//  reads the data member qint64 QQmlProfilerData::time
extern "C" Q_DECL_EXPORT
qint64 ritual_get_16QQmlProfilerData4time(QQmlProfilerData *self) {
  return self->time;
}

//  writes the data member qint64 QQmlProfilerData::time
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlProfilerData4time(
    QQmlProfilerData *self,
    qint64 value) {
  self->time = value;
}

//  reads the data member quintptr QQmlProfilerData::locationId
extern "C" Q_DECL_EXPORT
quintptr ritual_get_16QQmlProfilerData10locationId(QQmlProfilerData *self) {
  return self->locationId;
}

//  writes the data member quintptr QQmlProfilerData::locationId
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlProfilerData10locationId(
    QQmlProfilerData *self,
    quintptr value) {
  self->locationId = value;
}

//  reads the data member int QQmlProfilerData::messageType
extern "C" Q_DECL_EXPORT
int ritual_get_16QQmlProfilerData11messageType(QQmlProfilerData *self) {
  return self->messageType;
}

//  writes the data member int QQmlProfilerData::messageType
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlProfilerData11messageType(
    QQmlProfilerData *self,
    int value) {
  self->messageType = value;
}

//  reads the data member RangeType QQmlProfilerData::detailType
extern "C" Q_DECL_EXPORT
QQmlProfilerDefinitions::RangeType ritual_get_16QQmlProfilerData10detailType(
    QQmlProfilerData *self) {
  return self->detailType;
}

//  writes the data member RangeType QQmlProfilerData::detailType
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlProfilerData10detailType(
    QQmlProfilerData *self,
    QQmlProfilerDefinitions::RangeType value) {
  self->detailType = value;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))

//  the QMetaType of QQmlProfilerData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlProfilerData() {
  return new QMetaType(QMetaType::fromType<QQmlProfilerData>());
}

//  the QMetaType of QList<QQmlProfilerData>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlProfilerData() {
  return new QMetaType(QMetaType::fromType<QList<QQmlProfilerData>>());
}

//  the QMetaSequence of QList<QQmlProfilerData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlProfilerData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlProfilerData>>());
}

#endif  // !(!QT_CONFIG(qml_debug))
