//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickprofiler_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickprofiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qlist.h>

//  QQuickProfilerData::QQuickProfilerData()
extern "C" Q_DECL_EXPORT
QQuickProfilerData *ritual_ZN18QQuickProfilerDataC1Ev() {
  return new QQuickProfilerData();
}

//  QQuickProfilerData::QQuickProfilerData(qint64 time, int messageType, int
//      detailType, const QUrl &url, int x, int y, int framerate, int count)
extern "C" Q_DECL_EXPORT
QQuickProfilerData *ritual_ZN18QQuickProfilerDataC1ExiiRK4QUrliiii(
    qint64 time,
    int messageType,
    int detailType,
    const QUrl *url,
    int x,
    int y,
    int framerate,
    int count) {
  return new QQuickProfilerData(
      time,
      messageType,
      detailType,
      *url,
      x,
      y,
      framerate,
      count);
}

//  QQuickProfilerData::QQuickProfilerData(qint64 time, int messageType, int
//      detailType, int framerateOrInputType, int countOrInputA, int
//      threadIdOrInputB)
extern "C" Q_DECL_EXPORT
QQuickProfilerData *ritual_ZN18QQuickProfilerDataC1Exiiiii(
    qint64 time,
    int messageType,
    int detailType,
    int framerateOrInputType,
    int countOrInputA,
    int threadIdOrInputB) {
  return new QQuickProfilerData(
      time,
      messageType,
      detailType,
      framerateOrInputType,
      countOrInputA,
      threadIdOrInputB);
}

//  QQuickProfilerData::QQuickProfilerData(qint64 time, int messageType, int
//      detailType, qint64 d1, qint64 d2, qint64 d3, qint64 d4, qint64 d5)
extern "C" Q_DECL_EXPORT
QQuickProfilerData *ritual_ZN18QQuickProfilerDataC1Exiixxxxx(
    qint64 time,
    int messageType,
    int detailType,
    qint64 d1,
    qint64 d2,
    qint64 d3,
    qint64 d4,
    qint64 d5) {
  return new QQuickProfilerData(
      time,
      messageType,
      detailType,
      d1,
      d2,
      d3,
      d4,
      d5);
}

//  QQuickProfilerData::~QQuickProfilerData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickProfilerDataD1Ev(QQuickProfilerData *self) {
  delete self;
}

//  QList<QQuickProfilerData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickProfilerData> *ritual_list_make_QQuickProfilerData() {
  return new QList<QQuickProfilerData>();
}

//  void QList<QQuickProfilerData>::append(const QQuickProfilerData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickProfilerData(
    QList<QQuickProfilerData> *self,
    const QQuickProfilerData *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickProfilerData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickProfilerData(
    const QList<QQuickProfilerData> *self) {
  return self->size();
}

//  const QQuickProfilerData &QList<QQuickProfilerData>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQuickProfilerData *ritual_list_at_QQuickProfilerData(
    const QList<QQuickProfilerData> *self,
    long long index) {
  return new QQuickProfilerData(self->at(index));
}

//  QList<QQuickProfilerData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickProfilerData(QList<QQuickProfilerData> *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))

//  QQuickProfilerData::QQuickProfilerData(const QQuickProfilerData &other)
extern "C" Q_DECL_EXPORT
QQuickProfilerData *ritual_ZN18QQuickProfilerDataC1ERKS_(
    const QQuickProfilerData *other) {
  return new QQuickProfilerData(*other);
}

//  reads the data member qint64 QQuickProfilerData::time
extern "C" Q_DECL_EXPORT
qint64 ritual_get_18QQuickProfilerData4time(QQuickProfilerData *self) {
  return self->time;
}

//  writes the data member qint64 QQuickProfilerData::time
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickProfilerData4time(
    QQuickProfilerData *self,
    qint64 value) {
  self->time = value;
}

//  reads the data member int QQuickProfilerData::messageType
extern "C" Q_DECL_EXPORT
int ritual_get_18QQuickProfilerData11messageType(QQuickProfilerData *self) {
  return self->messageType;
}

//  writes the data member int QQuickProfilerData::messageType
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickProfilerData11messageType(
    QQuickProfilerData *self,
    int value) {
  self->messageType = value;
}

//  reads the data member int QQuickProfilerData::detailType
extern "C" Q_DECL_EXPORT
int ritual_get_18QQuickProfilerData10detailType(QQuickProfilerData *self) {
  return self->detailType;
}

//  writes the data member int QQuickProfilerData::detailType
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickProfilerData10detailType(
    QQuickProfilerData *self,
    int value) {
  self->detailType = value;
}

//  reads the data member QUrl QQuickProfilerData::detailUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_18QQuickProfilerData9detailUrl(QQuickProfilerData *self) {
  return &self->detailUrl;
}

//  writes the data member QUrl QQuickProfilerData::detailUrl
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickProfilerData9detailUrl(
    QQuickProfilerData *self,
    const QUrl *value) {
  self->detailUrl = *value;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))

//  the QMetaType of QQuickProfilerData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickProfilerData() {
  return new QMetaType(QMetaType::fromType<QQuickProfilerData>());
}

//  the QMetaType of QList<QQuickProfilerData>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickProfilerData() {
  return new QMetaType(QMetaType::fromType<QList<QQuickProfilerData>>());
}

//  the QMetaSequence of QList<QQuickProfilerData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickProfilerData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickProfilerData>>());
}

#endif  // !(!QT_CONFIG(qml_debug))
