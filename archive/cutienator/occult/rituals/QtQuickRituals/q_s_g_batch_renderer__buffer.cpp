//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBatchRenderer::Buffer::~Buffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer6BufferD1Ev(QSGBatchRenderer::Buffer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGBatchRenderer::Buffer::Buffer()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Buffer *ritual_ZN16QSGBatchRenderer6BufferC1Ev() {
  return new QSGBatchRenderer::Buffer();
}

//  QSGBatchRenderer::Buffer::Buffer(const QSGBatchRenderer::Buffer &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Buffer *ritual_ZN16QSGBatchRenderer6BufferC1ERKS0_(
    const QSGBatchRenderer::Buffer *other) {
  return new QSGBatchRenderer::Buffer(*other);
}

//  reads the data member quint32 QSGBatchRenderer::Buffer::size
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QSGBatchRenderer6Buffer4size(
    QSGBatchRenderer::Buffer *self) {
  return self->size;
}

//  writes the data member quint32 QSGBatchRenderer::Buffer::size
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer6Buffer4size(
    QSGBatchRenderer::Buffer *self,
    quint32 value) {
  self->size = value;
}

//  reads the data member char * QSGBatchRenderer::Buffer::data
extern "C" Q_DECL_EXPORT
char *ritual_get_16QSGBatchRenderer6Buffer4data(
    QSGBatchRenderer::Buffer *self) {
  return self->data;
}

//  writes the data member char * QSGBatchRenderer::Buffer::data
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer6Buffer4data(
    QSGBatchRenderer::Buffer *self,
    char *value) {
  self->data = value;
}

//  reads the data member QRhiBuffer * QSGBatchRenderer::Buffer::buf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_16QSGBatchRenderer6Buffer3buf(
    QSGBatchRenderer::Buffer *self) {
  return self->buf;
}

//  writes the data member QRhiBuffer * QSGBatchRenderer::Buffer::buf
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer6Buffer3buf(
    QSGBatchRenderer::Buffer *self,
    QRhiBuffer *value) {
  self->buf = value;
}

//  reads the data member uint
//      QSGBatchRenderer::Buffer::nonDynamicChangeCount
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer6Buffer21nonDynamicChangeCount(
    QSGBatchRenderer::Buffer *self) {
  return self->nonDynamicChangeCount;
}

//  writes the data member uint
//      QSGBatchRenderer::Buffer::nonDynamicChangeCount
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer6Buffer21nonDynamicChangeCount(
    QSGBatchRenderer::Buffer *self,
    uint value) {
  self->nonDynamicChangeCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::Buffer, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_Buffer() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::Buffer>());
}
