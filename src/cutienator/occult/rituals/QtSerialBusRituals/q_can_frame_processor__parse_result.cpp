//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/qcanframeprocessor.h, Qt 6.12.0. Changes made here are lost.
#include <QtSerialBus/qcanframeprocessor.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <QtCore/qmetatype.h>

//  QCanFrameProcessor::ParseResult::ParseResult()
extern "C" Q_DECL_EXPORT
QCanFrameProcessor::ParseResult *ritual_ZN18QCanFrameProcessor11ParseResultC1Ev() {
  return new QCanFrameProcessor::ParseResult();
}

//  QCanFrameProcessor::ParseResult::ParseResult(const
//      QCanFrameProcessor::ParseResult &other)
extern "C" Q_DECL_EXPORT
QCanFrameProcessor::ParseResult *ritual_ZN18QCanFrameProcessor11ParseResultC1ERKS0_(
    const QCanFrameProcessor::ParseResult *other) {
  return new QCanFrameProcessor::ParseResult(*other);
}

//  QCanFrameProcessor::ParseResult::~ParseResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCanFrameProcessor11ParseResultD1Ev(
    QCanFrameProcessor::ParseResult *self) {
  delete self;
}

//  reads the data member QtCanBus::UniqueId
//      QCanFrameProcessor::ParseResult::uniqueId
extern "C" Q_DECL_EXPORT
QtCanBus::UniqueId ritual_get_18QCanFrameProcessor11ParseResult8uniqueId(
    QCanFrameProcessor::ParseResult *self) {
  return self->uniqueId;
}

//  writes the data member QtCanBus::UniqueId
//      QCanFrameProcessor::ParseResult::uniqueId
extern "C" Q_DECL_EXPORT
void ritual_set_18QCanFrameProcessor11ParseResult8uniqueId(
    QCanFrameProcessor::ParseResult *self,
    QtCanBus::UniqueId value) {
  self->uniqueId = value;
}

//  reads the data member QVariantMap
//      QCanFrameProcessor::ParseResult::signalValues
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_get_18QCanFrameProcessor11ParseResult12signalValues(
    QCanFrameProcessor::ParseResult *self) {
  return &self->signalValues;
}

//  writes the data member QVariantMap
//      QCanFrameProcessor::ParseResult::signalValues
extern "C" Q_DECL_EXPORT
void ritual_set_18QCanFrameProcessor11ParseResult12signalValues(
    QCanFrameProcessor::ParseResult *self,
    const QMap<QString, QVariant> *value) {
  self->signalValues = *value;
}

//  the QMetaType of QCanFrameProcessor::ParseResult, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanFrameProcessor_ParseResult() {
  return new QMetaType(QMetaType::fromType<QCanFrameProcessor::ParseResult>());
}
