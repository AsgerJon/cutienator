//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qquick3dprofiler_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQuick3DUtils/qtquick3dutilsexports.h>
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qquick3dprofiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DProfilerData::QQuick3DProfilerData()
extern "C" Q_DECL_EXPORT
QQuick3DProfilerData *ritual_ZN20QQuick3DProfilerDataC1Ev() {
  return new QQuick3DProfilerData();
}

//  QQuick3DProfilerData::QQuick3DProfilerData(qint64 time, int messageType,
//      int detailType, qint64 d1, qint64 d2)
extern "C" Q_DECL_EXPORT
QQuick3DProfilerData *ritual_ZN20QQuick3DProfilerDataC1Exiixx(
    qint64 time,
    int messageType,
    int detailType,
    qint64 d1,
    qint64 d2) {
  return new QQuick3DProfilerData(time, messageType, detailType, d1, d2);
}

//  QQuick3DProfilerData::QQuick3DProfilerData(qint64 time, int messageType,
//      int detailType, qint64 d1, qint64 d2, const QList<int> &ids)
extern "C" Q_DECL_EXPORT
QQuick3DProfilerData *ritual_ZN20QQuick3DProfilerDataC1ExiixxRK5QListIiE(
    qint64 time,
    int messageType,
    int detailType,
    qint64 d1,
    qint64 d2,
    const QList<int> *ids) {
  return new QQuick3DProfilerData(
      time,
      messageType,
      detailType,
      d1,
      d2,
      *ids);
}

//  QQuick3DProfilerData::~QQuick3DProfilerData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DProfilerDataD1Ev(QQuick3DProfilerData *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))

//  QQuick3DProfilerData::QQuick3DProfilerData(const QQuick3DProfilerData
//      &other)
extern "C" Q_DECL_EXPORT
QQuick3DProfilerData *ritual_ZN20QQuick3DProfilerDataC1ERKS_(
    const QQuick3DProfilerData *other) {
  return new QQuick3DProfilerData(*other);
}

//  reads the data member qint64 QQuick3DProfilerData::time
extern "C" Q_DECL_EXPORT
qint64 ritual_get_20QQuick3DProfilerData4time(QQuick3DProfilerData *self) {
  return self->time;
}

//  writes the data member qint64 QQuick3DProfilerData::time
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DProfilerData4time(
    QQuick3DProfilerData *self,
    qint64 value) {
  self->time = value;
}

//  reads the data member qint32 QQuick3DProfilerData::messageType
extern "C" Q_DECL_EXPORT
qint32 ritual_get_20QQuick3DProfilerData11messageType(
    QQuick3DProfilerData *self) {
  return self->messageType;
}

//  writes the data member qint32 QQuick3DProfilerData::messageType
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DProfilerData11messageType(
    QQuick3DProfilerData *self,
    qint32 value) {
  self->messageType = value;
}

//  reads the data member qint32 QQuick3DProfilerData::detailType
extern "C" Q_DECL_EXPORT
qint32 ritual_get_20QQuick3DProfilerData10detailType(
    QQuick3DProfilerData *self) {
  return self->detailType;
}

//  writes the data member qint32 QQuick3DProfilerData::detailType
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DProfilerData10detailType(
    QQuick3DProfilerData *self,
    qint32 value) {
  self->detailType = value;
}

//  reads the data member qint64 QQuick3DProfilerData::subdata1
extern "C" Q_DECL_EXPORT
qint64 ritual_get_20QQuick3DProfilerData8subdata1(
    QQuick3DProfilerData *self) {
  return self->subdata1;
}

//  writes the data member qint64 QQuick3DProfilerData::subdata1
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DProfilerData8subdata1(
    QQuick3DProfilerData *self,
    qint64 value) {
  self->subdata1 = value;
}

//  reads the data member qint64 QQuick3DProfilerData::subdata2
extern "C" Q_DECL_EXPORT
qint64 ritual_get_20QQuick3DProfilerData8subdata2(
    QQuick3DProfilerData *self) {
  return self->subdata2;
}

//  writes the data member qint64 QQuick3DProfilerData::subdata2
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DProfilerData8subdata2(
    QQuick3DProfilerData *self,
    qint64 value) {
  self->subdata2 = value;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

#if !(!QT_CONFIG(qml_debug))

//  QList<QQuick3DProfilerData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DProfilerData> *ritual_list_make_QQuick3DProfilerData() {
  return new QList<QQuick3DProfilerData>();
}

//  void QList<QQuick3DProfilerData>::append(const QQuick3DProfilerData
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DProfilerData(
    QList<QQuick3DProfilerData> *self,
    const QQuick3DProfilerData *element) {
  self->append(*element);
}

//  qsizetype QList<QQuick3DProfilerData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DProfilerData(
    const QList<QQuick3DProfilerData> *self) {
  return self->size();
}

//  const QQuick3DProfilerData &QList<QQuick3DProfilerData>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQuick3DProfilerData *ritual_list_at_QQuick3DProfilerData(
    const QList<QQuick3DProfilerData> *self,
    long long index) {
  return new QQuick3DProfilerData(self->at(index));
}

//  QList<QQuick3DProfilerData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DProfilerData(
    QList<QQuick3DProfilerData> *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))

//  the QMetaType of QQuick3DProfilerData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DProfilerData() {
  return new QMetaType(QMetaType::fromType<QQuick3DProfilerData>());
}

//  the QMetaType of QList<QQuick3DProfilerData>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DProfilerData() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DProfilerData>>());
}

//  the QMetaSequence of QList<QQuick3DProfilerData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DProfilerData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DProfilerData>>());
}

#endif  // !(!QT_CONFIG(qml_debug))
