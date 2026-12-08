//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiStats::~QRhiStats()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiStatsD1Ev(QRhiStats *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiStats::QRhiStats()
extern "C" Q_DECL_EXPORT
QRhiStats *ritual_ZN9QRhiStatsC1Ev() {
  return new QRhiStats();
}

//  QRhiStats::QRhiStats(const QRhiStats &other)
extern "C" Q_DECL_EXPORT
QRhiStats *ritual_ZN9QRhiStatsC1ERKS_(const QRhiStats *other) {
  return new QRhiStats(*other);
}

//  reads the data member qint64 QRhiStats::totalPipelineCreationTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_9QRhiStats25totalPipelineCreationTime(QRhiStats *self) {
  return self->totalPipelineCreationTime;
}

//  writes the data member qint64 QRhiStats::totalPipelineCreationTime
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiStats25totalPipelineCreationTime(
    QRhiStats *self,
    qint64 value) {
  self->totalPipelineCreationTime = value;
}

//  reads the data member quint32 QRhiStats::blockCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_9QRhiStats10blockCount(QRhiStats *self) {
  return self->blockCount;
}

//  writes the data member quint32 QRhiStats::blockCount
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiStats10blockCount(QRhiStats *self, quint32 value) {
  self->blockCount = value;
}

//  reads the data member quint32 QRhiStats::allocCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_9QRhiStats10allocCount(QRhiStats *self) {
  return self->allocCount;
}

//  writes the data member quint32 QRhiStats::allocCount
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiStats10allocCount(QRhiStats *self, quint32 value) {
  self->allocCount = value;
}

//  reads the data member quint64 QRhiStats::usedBytes
extern "C" Q_DECL_EXPORT
quint64 ritual_get_9QRhiStats9usedBytes(QRhiStats *self) {
  return self->usedBytes;
}

//  writes the data member quint64 QRhiStats::usedBytes
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiStats9usedBytes(QRhiStats *self, quint64 value) {
  self->usedBytes = value;
}

//  reads the data member quint64 QRhiStats::unusedBytes
extern "C" Q_DECL_EXPORT
quint64 ritual_get_9QRhiStats11unusedBytes(QRhiStats *self) {
  return self->unusedBytes;
}

//  writes the data member quint64 QRhiStats::unusedBytes
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiStats11unusedBytes(QRhiStats *self, quint64 value) {
  self->unusedBytes = value;
}

//  reads the data member quint64 QRhiStats::totalUsageBytes
extern "C" Q_DECL_EXPORT
quint64 ritual_get_9QRhiStats15totalUsageBytes(QRhiStats *self) {
  return self->totalUsageBytes;
}

//  writes the data member quint64 QRhiStats::totalUsageBytes
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiStats15totalUsageBytes(QRhiStats *self, quint64 value) {
  self->totalUsageBytes = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiStats, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiStats() {
  return new QMetaType(QMetaType::fromType<QRhiStats>());
}
