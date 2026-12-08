//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtimezone.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(timezone)
#include <QtCore/qtimezone.h>
#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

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

//  QTimeZone::OffsetData::~OffsetData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTimeZone10OffsetDataD1Ev(QTimeZone::OffsetData *self) {
  delete self;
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

//  the QMetaType of QTimeZone::OffsetData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTimeZone_OffsetData() {
  return new QMetaType(QMetaType::fromType<QTimeZone::OffsetData>());
}

//  QList<QTimeZone::OffsetData>::QList()
extern "C" Q_DECL_EXPORT
QList<QTimeZone::OffsetData> *ritual_list_make_QTimeZone__OffsetData() {
  return new QList<QTimeZone::OffsetData>();
}

//  void QList<QTimeZone::OffsetData>::append(const QTimeZone::OffsetData
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTimeZone__OffsetData(
    QList<QTimeZone::OffsetData> *self,
    const QTimeZone::OffsetData *element) {
  self->append(*element);
}

//  qsizetype QList<QTimeZone::OffsetData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTimeZone__OffsetData(
    const QList<QTimeZone::OffsetData> *self) {
  return self->size();
}

//  const QTimeZone::OffsetData &QList<QTimeZone::OffsetData>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QTimeZone::OffsetData *ritual_list_at_QTimeZone__OffsetData(
    const QList<QTimeZone::OffsetData> *self,
    long long index) {
  return new QTimeZone::OffsetData(self->at(index));
}

//  QList<QTimeZone::OffsetData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTimeZone__OffsetData(
    QList<QTimeZone::OffsetData> *self) {
  delete self;
}

//  the QMetaType of QList<QTimeZone::OffsetData>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTimeZone__OffsetData() {
  return new QMetaType(QMetaType::fromType<QList<QTimeZone::OffsetData>>());
}

//  the QMetaSequence of QList<QTimeZone::OffsetData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTimeZone__OffsetData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTimeZone::OffsetData>>());
}

#endif  // QT_CONFIG(timezone)
