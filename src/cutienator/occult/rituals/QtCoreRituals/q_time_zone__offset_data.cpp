//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtimezone.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(timezone)
#include <QtCore/qtimezone.h>

//  QTimeZone::OffsetData::~OffsetData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTimeZone10OffsetDataD1Ev(QTimeZone::OffsetData *self) {
  delete self;
}

#endif  // QT_CONFIG(timezone)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(timezone)
#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>

//  QTimeZone::OffsetData::OffsetData()
extern "C" Q_DECL_EXPORT
QTimeZone::OffsetData *ritual_ZN9QTimeZone10OffsetDataC1Ev() {
  return new QTimeZone::OffsetData();
}

//  QTimeZone::OffsetData::OffsetData(const QTimeZone::OffsetData &other)
extern "C" Q_DECL_EXPORT
QTimeZone::OffsetData *ritual_ZN9QTimeZone10OffsetDataC1ERKS0_(
    const QTimeZone::OffsetData *other) {
  return new QTimeZone::OffsetData(*other);
}

//  reads the data member QString QTimeZone::OffsetData::abbreviation
extern "C" Q_DECL_EXPORT
QString *ritual_get_9QTimeZone10OffsetData12abbreviation(
    QTimeZone::OffsetData *self) {
  return new QString(self->abbreviation);
}

//  writes the data member QString QTimeZone::OffsetData::abbreviation
extern "C" Q_DECL_EXPORT
void ritual_set_9QTimeZone10OffsetData12abbreviation(
    QTimeZone::OffsetData *self,
    const QString *value) {
  self->abbreviation = *value;
}

//  reads the data member QDateTime QTimeZone::OffsetData::atUtc
extern "C" Q_DECL_EXPORT
QDateTime *ritual_get_9QTimeZone10OffsetData5atUtc(
    QTimeZone::OffsetData *self) {
  return &self->atUtc;
}

//  writes the data member QDateTime QTimeZone::OffsetData::atUtc
extern "C" Q_DECL_EXPORT
void ritual_set_9QTimeZone10OffsetData5atUtc(
    QTimeZone::OffsetData *self,
    const QDateTime *value) {
  self->atUtc = *value;
}

//  reads the data member int QTimeZone::OffsetData::offsetFromUtc
extern "C" Q_DECL_EXPORT
int ritual_get_9QTimeZone10OffsetData13offsetFromUtc(
    QTimeZone::OffsetData *self) {
  return self->offsetFromUtc;
}

//  writes the data member int QTimeZone::OffsetData::offsetFromUtc
extern "C" Q_DECL_EXPORT
void ritual_set_9QTimeZone10OffsetData13offsetFromUtc(
    QTimeZone::OffsetData *self,
    int value) {
  self->offsetFromUtc = value;
}

//  reads the data member int QTimeZone::OffsetData::standardTimeOffset
extern "C" Q_DECL_EXPORT
int ritual_get_9QTimeZone10OffsetData18standardTimeOffset(
    QTimeZone::OffsetData *self) {
  return self->standardTimeOffset;
}

//  writes the data member int QTimeZone::OffsetData::standardTimeOffset
extern "C" Q_DECL_EXPORT
void ritual_set_9QTimeZone10OffsetData18standardTimeOffset(
    QTimeZone::OffsetData *self,
    int value) {
  self->standardTimeOffset = value;
}

//  reads the data member int QTimeZone::OffsetData::daylightTimeOffset
extern "C" Q_DECL_EXPORT
int ritual_get_9QTimeZone10OffsetData18daylightTimeOffset(
    QTimeZone::OffsetData *self) {
  return self->daylightTimeOffset;
}

//  writes the data member int QTimeZone::OffsetData::daylightTimeOffset
extern "C" Q_DECL_EXPORT
void ritual_set_9QTimeZone10OffsetData18daylightTimeOffset(
    QTimeZone::OffsetData *self,
    int value) {
  self->daylightTimeOffset = value;
}

#endif  // QT_CONFIG(timezone)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(timezone)

//  the QMetaType of QTimeZone::OffsetData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTimeZone_OffsetData() {
  return new QMetaType(QMetaType::fromType<QTimeZone::OffsetData>());
}

#endif  // QT_CONFIG(timezone)
