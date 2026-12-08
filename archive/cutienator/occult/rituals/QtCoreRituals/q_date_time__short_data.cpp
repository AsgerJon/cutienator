//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qdatetime.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qdatetime.h>
#include <QtCore/QDateTime>

//  bool operator==(ShortData lhs, ShortData rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN9QDateTime9ShortDataES0_(
    const QDateTime::ShortData *lhs,
    const QDateTime::ShortData *rhs) {
  return operator==(*lhs, *rhs);
}

//  QDateTime::ShortData::ShortData()
extern "C" Q_DECL_EXPORT
QDateTime::ShortData *ritual_ZN9QDateTime9ShortDataC1Ev() {
  return new QDateTime::ShortData();
}

#if !(QT_VERSION >= QT_VERSION_CHECK(7,0,0) || defined(QT_BOOTSTRAPPED))
#if Q_BYTE_ORDER == Q_LITTLE_ENDIAN
//  reads the data member quintptr QDateTime::ShortData::status
extern "C" Q_DECL_EXPORT
quintptr ritual_get_9QDateTime9ShortData6status(QDateTime::ShortData *self) {
  return self->status;
}
#endif  // Q_BYTE_ORDER == Q_LITTLE_ENDIAN
#endif

#if !(QT_VERSION >= QT_VERSION_CHECK(7,0,0) || defined(QT_BOOTSTRAPPED))
#if Q_BYTE_ORDER == Q_LITTLE_ENDIAN
//  writes the data member quintptr QDateTime::ShortData::status
extern "C" Q_DECL_EXPORT
void ritual_set_9QDateTime9ShortData6status(
    QDateTime::ShortData *self,
    quintptr value) {
  self->status = value;
}
#endif  // Q_BYTE_ORDER == Q_LITTLE_ENDIAN
#endif

#if !(QT_VERSION >= QT_VERSION_CHECK(7,0,0) || defined(QT_BOOTSTRAPPED))
//  reads the data member qintptr QDateTime::ShortData::msecs
extern "C" Q_DECL_EXPORT
qintptr ritual_get_9QDateTime9ShortData5msecs(QDateTime::ShortData *self) {
  return self->msecs;
}
#endif

#if !(QT_VERSION >= QT_VERSION_CHECK(7,0,0) || defined(QT_BOOTSTRAPPED))
//  writes the data member qintptr QDateTime::ShortData::msecs
extern "C" Q_DECL_EXPORT
void ritual_set_9QDateTime9ShortData5msecs(
    QDateTime::ShortData *self,
    qintptr value) {
  self->msecs = value;
}
#endif

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QDateTime::ShortData::~ShortData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QDateTime9ShortDataD1Ev(QDateTime::ShortData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDateTime::ShortData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDateTime_ShortData() {
  return new QMetaType(QMetaType::fromType<QDateTime::ShortData>());
}
