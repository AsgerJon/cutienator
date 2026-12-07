//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickmultipointhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickmultipointhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickMultiPointHandler::PointData::PointData()
extern "C" Q_DECL_EXPORT
QQuickMultiPointHandler::PointData *ritual_ZN23QQuickMultiPointHandler9PointDataC1Ev() {
  return new QQuickMultiPointHandler::PointData();
}

//  QQuickMultiPointHandler::PointData::PointData(quint64 id, qreal angle)
extern "C" Q_DECL_EXPORT
QQuickMultiPointHandler::PointData *ritual_ZN23QQuickMultiPointHandler9PointDataC1Eyd(
    quint64 id,
    qreal angle) {
  return new QQuickMultiPointHandler::PointData(id, angle);
}

//  reads the data member quint64 QQuickMultiPointHandler::PointData::id
extern "C" Q_DECL_EXPORT
quint64 ritual_get_23QQuickMultiPointHandler9PointData2id(
    QQuickMultiPointHandler::PointData *self) {
  return self->id;
}

//  writes the data member quint64 QQuickMultiPointHandler::PointData::id
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickMultiPointHandler9PointData2id(
    QQuickMultiPointHandler::PointData *self,
    quint64 value) {
  self->id = value;
}

//  reads the data member qreal QQuickMultiPointHandler::PointData::angle
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QQuickMultiPointHandler9PointData5angle(
    QQuickMultiPointHandler::PointData *self) {
  return self->angle;
}

//  writes the data member qreal QQuickMultiPointHandler::PointData::angle
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickMultiPointHandler9PointData5angle(
    QQuickMultiPointHandler::PointData *self,
    qreal value) {
  self->angle = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQuickMultiPointHandler::PointData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickMultiPointHandler::PointData> *ritual_list_make_QQuickMultiPointHandler__PointData() {
  return new QList<QQuickMultiPointHandler::PointData>();
}

//  void QList<QQuickMultiPointHandler::PointData>::append(const
//      QQuickMultiPointHandler::PointData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickMultiPointHandler__PointData(
    QList<QQuickMultiPointHandler::PointData> *self,
    const QQuickMultiPointHandler::PointData *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickMultiPointHandler::PointData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickMultiPointHandler__PointData(
    const QList<QQuickMultiPointHandler::PointData> *self) {
  return self->size();
}

//  const QQuickMultiPointHandler::PointData
//      &QList<QQuickMultiPointHandler::PointData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickMultiPointHandler::PointData *ritual_list_at_QQuickMultiPointHandler__PointData(
    const QList<QQuickMultiPointHandler::PointData> *self,
    long long index) {
  return new QQuickMultiPointHandler::PointData(self->at(index));
}

//  QList<QQuickMultiPointHandler::PointData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickMultiPointHandler__PointData(
    QList<QQuickMultiPointHandler::PointData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuickMultiPointHandler::PointData::~PointData()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickMultiPointHandler9PointDataD1Ev(
    QQuickMultiPointHandler::PointData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickMultiPointHandler::PointData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickMultiPointHandler_PointData() {
  return new QMetaType(QMetaType::fromType<QQuickMultiPointHandler::PointData>());
}

//  the QMetaType of QList<QQuickMultiPointHandler::PointData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickMultiPointHandler__PointData() {
  return new QMetaType(QMetaType::fromType<QList<QQuickMultiPointHandler::PointData>>());
}

//  the QMetaSequence of QList<QQuickMultiPointHandler::PointData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickMultiPointHandler__PointData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickMultiPointHandler::PointData>>());
}
