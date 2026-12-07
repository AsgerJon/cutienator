//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgbounds3_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qbytearray.h>

//  void QSSGParticleBuffer::resize(int particleCount, int particleSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGParticleBuffer6resizeEii(
    QSSGParticleBuffer *self,
    int particleCount,
    int particleSize) {
  self->resize(particleCount, particleSize);
}

//  void QSSGParticleBuffer::resizeLine(int particleCount, int segmentCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGParticleBuffer10resizeLineEii(
    QSSGParticleBuffer *self,
    int particleCount,
    int segmentCount) {
  self->resizeLine(particleCount, segmentCount);
}

//  void QSSGParticleBuffer::setBounds(const QSSGBounds3 &bounds)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGParticleBuffer9setBoundsERK11QSSGBounds3(
    QSSGParticleBuffer *self,
    const QSSGBounds3 *bounds) {
  self->setBounds(*bounds);
}

//  char *QSSGParticleBuffer::pointer()
extern "C" Q_DECL_EXPORT
char *ritual_ZN18QSSGParticleBuffer7pointerEv(QSSGParticleBuffer *self) {
  return self->pointer();
}

//  const char *QSSGParticleBuffer::pointer() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK18QSSGParticleBuffer7pointerEv(
    const QSSGParticleBuffer *self) {
  return self->pointer();
}

//  int QSSGParticleBuffer::particlesPerSlice() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QSSGParticleBuffer17particlesPerSliceEv(
    const QSSGParticleBuffer *self) {
  return self->particlesPerSlice();
}

//  int QSSGParticleBuffer::sliceStride() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QSSGParticleBuffer11sliceStrideEv(
    const QSSGParticleBuffer *self) {
  return self->sliceStride();
}

//  int QSSGParticleBuffer::particleCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QSSGParticleBuffer13particleCountEv(
    const QSSGParticleBuffer *self) {
  return self->particleCount();
}

//  int QSSGParticleBuffer::sliceCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QSSGParticleBuffer10sliceCountEv(
    const QSSGParticleBuffer *self) {
  return self->sliceCount();
}

//  QSize QSSGParticleBuffer::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK18QSSGParticleBuffer4sizeEv(
    const QSSGParticleBuffer *self) {
  return new QSize(self->size());
}

//  QByteArray QSSGParticleBuffer::data() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK18QSSGParticleBuffer4dataEv(
    const QSSGParticleBuffer *self) {
  return new QByteArray(self->data());
}

//  QSSGBounds3 QSSGParticleBuffer::bounds() const
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_ZNK18QSSGParticleBuffer6boundsEv(
    const QSSGParticleBuffer *self) {
  return new QSSGBounds3(self->bounds());
}

//  int QSSGParticleBuffer::bufferSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QSSGParticleBuffer10bufferSizeEv(
    const QSSGParticleBuffer *self) {
  return self->bufferSize();
}

//  int QSSGParticleBuffer::serial() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QSSGParticleBuffer6serialEv(const QSSGParticleBuffer *self) {
  return self->serial();
}

//  int QSSGParticleBuffer::segments() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QSSGParticleBuffer8segmentsEv(
    const QSSGParticleBuffer *self) {
  return self->segments();
}

//  QSSGParticleBuffer::~QSSGParticleBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGParticleBufferD1Ev(QSSGParticleBuffer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGParticleBuffer::QSSGParticleBuffer()
extern "C" Q_DECL_EXPORT
QSSGParticleBuffer *ritual_ZN18QSSGParticleBufferC1Ev() {
  return new QSSGParticleBuffer();
}

//  QSSGParticleBuffer::QSSGParticleBuffer(const QSSGParticleBuffer &other)
extern "C" Q_DECL_EXPORT
QSSGParticleBuffer *ritual_ZN18QSSGParticleBufferC1ERKS_(
    const QSSGParticleBuffer *other) {
  return new QSSGParticleBuffer(*other);
}

//  reads the data member int QSSGParticleBuffer::m_particlesPerSlice
extern "C" Q_DECL_EXPORT
int ritual_get_18QSSGParticleBuffer19m_particlesPerSlice(
    QSSGParticleBuffer *self) {
  return self->m_particlesPerSlice;
}

//  writes the data member int QSSGParticleBuffer::m_particlesPerSlice
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGParticleBuffer19m_particlesPerSlice(
    QSSGParticleBuffer *self,
    int value) {
  self->m_particlesPerSlice = value;
}

//  reads the data member int QSSGParticleBuffer::m_sliceStride
extern "C" Q_DECL_EXPORT
int ritual_get_18QSSGParticleBuffer13m_sliceStride(
    QSSGParticleBuffer *self) {
  return self->m_sliceStride;
}

//  writes the data member int QSSGParticleBuffer::m_sliceStride
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGParticleBuffer13m_sliceStride(
    QSSGParticleBuffer *self,
    int value) {
  self->m_sliceStride = value;
}

//  reads the data member int QSSGParticleBuffer::m_particleCount
extern "C" Q_DECL_EXPORT
int ritual_get_18QSSGParticleBuffer15m_particleCount(
    QSSGParticleBuffer *self) {
  return self->m_particleCount;
}

//  writes the data member int QSSGParticleBuffer::m_particleCount
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGParticleBuffer15m_particleCount(
    QSSGParticleBuffer *self,
    int value) {
  self->m_particleCount = value;
}

//  reads the data member int QSSGParticleBuffer::m_serial
extern "C" Q_DECL_EXPORT
int ritual_get_18QSSGParticleBuffer8m_serial(QSSGParticleBuffer *self) {
  return self->m_serial;
}

//  writes the data member int QSSGParticleBuffer::m_serial
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGParticleBuffer8m_serial(
    QSSGParticleBuffer *self,
    int value) {
  self->m_serial = value;
}

//  reads the data member int QSSGParticleBuffer::m_segments
extern "C" Q_DECL_EXPORT
int ritual_get_18QSSGParticleBuffer10m_segments(QSSGParticleBuffer *self) {
  return self->m_segments;
}

//  writes the data member int QSSGParticleBuffer::m_segments
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGParticleBuffer10m_segments(
    QSSGParticleBuffer *self,
    int value) {
  self->m_segments = value;
}

//  reads the data member QSize QSSGParticleBuffer::m_size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_18QSSGParticleBuffer6m_size(QSSGParticleBuffer *self) {
  return &self->m_size;
}

//  writes the data member QSize QSSGParticleBuffer::m_size
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGParticleBuffer6m_size(
    QSSGParticleBuffer *self,
    const QSize *value) {
  self->m_size = *value;
}

//  reads the data member QByteArray QSSGParticleBuffer::m_particleBuffer
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QSSGParticleBuffer16m_particleBuffer(
    QSSGParticleBuffer *self) {
  return &self->m_particleBuffer;
}

//  writes the data member QByteArray QSSGParticleBuffer::m_particleBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGParticleBuffer16m_particleBuffer(
    QSSGParticleBuffer *self,
    const QByteArray *value) {
  self->m_particleBuffer = *value;
}

//  reads the data member QSSGBounds3 QSSGParticleBuffer::m_bounds
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_get_18QSSGParticleBuffer8m_bounds(
    QSSGParticleBuffer *self) {
  return &self->m_bounds;
}

//  writes the data member QSSGBounds3 QSSGParticleBuffer::m_bounds
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGParticleBuffer8m_bounds(
    QSSGParticleBuffer *self,
    const QSSGBounds3 *value) {
  self->m_bounds = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGParticleBuffer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGParticleBuffer() {
  return new QMetaType(QMetaType::fromType<QSSGParticleBuffer>());
}
