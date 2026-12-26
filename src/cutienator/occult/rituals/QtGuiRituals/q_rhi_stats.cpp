//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiStats, a struct: how long Qt's rendering layer took to make its
//  pipelines, and how much memory its buffers and textures take. Qt declares
//  it in 'rhi/qrhi.h' and gives its objects in 'QRhi::statistics'. It has
//  data members alone, each read and written by rituals of its own. The dev
//  tooling writes no ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  QRhiStats::QRhiStats(), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiStats *ritual_cute_rhi_stats_new() {
  return new QRhiStats();
}

//  QRhiStats::QRhiStats(const QRhiStats &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiStats *ritual_cute_rhi_stats_copy(const QRhiStats *other) {
  return new QRhiStats(*other);
}

//  QRhiStats::~QRhiStats(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_stats_drop(QRhiStats *self) {
  delete self;
}

//  reads the data member qint64 QRhiStats::totalPipelineCreationTime
extern "C" Q_DECL_EXPORT
qint64 ritual_cute_rhi_stats_total_pipeline_creation_time(
    const QRhiStats *self) {
  return self->totalPipelineCreationTime;
}

//  writes the data member qint64 QRhiStats::totalPipelineCreationTime
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_stats_set_total_pipeline_creation_time(
    QRhiStats *self,
    qint64 value) {
  self->totalPipelineCreationTime = value;
}

//  reads the data member quint32 QRhiStats::blockCount
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_stats_block_count(const QRhiStats *self) {
  return self->blockCount;
}

//  writes the data member quint32 QRhiStats::blockCount
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_stats_set_block_count(QRhiStats *self, quint32 value) {
  self->blockCount = value;
}

//  reads the data member quint32 QRhiStats::allocCount
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_stats_alloc_count(const QRhiStats *self) {
  return self->allocCount;
}

//  writes the data member quint32 QRhiStats::allocCount
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_stats_set_alloc_count(QRhiStats *self, quint32 value) {
  self->allocCount = value;
}

//  reads the data member quint64 QRhiStats::usedBytes
extern "C" Q_DECL_EXPORT
quint64 ritual_cute_rhi_stats_used_bytes(const QRhiStats *self) {
  return self->usedBytes;
}

//  writes the data member quint64 QRhiStats::usedBytes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_stats_set_used_bytes(QRhiStats *self, quint64 value) {
  self->usedBytes = value;
}

//  reads the data member quint64 QRhiStats::unusedBytes
extern "C" Q_DECL_EXPORT
quint64 ritual_cute_rhi_stats_unused_bytes(const QRhiStats *self) {
  return self->unusedBytes;
}

//  writes the data member quint64 QRhiStats::unusedBytes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_stats_set_unused_bytes(QRhiStats *self, quint64 value) {
  self->unusedBytes = value;
}

//  reads the data member quint64 QRhiStats::totalUsageBytes
extern "C" Q_DECL_EXPORT
quint64 ritual_cute_rhi_stats_total_usage_bytes(const QRhiStats *self) {
  return self->totalUsageBytes;
}

//  writes the data member quint64 QRhiStats::totalUsageBytes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_stats_set_total_usage_bytes(
    QRhiStats *self,
    quint64 value) {
  self->totalUsageBytes = value;
}

//  the QMetaType of QRhiStats,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiStats() {
  return new QMetaType(QMetaType::fromType<QRhiStats>());
}

