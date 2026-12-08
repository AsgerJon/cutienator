//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhigles2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGles2RenderTargetData::QGles2RenderTargetData(QRhiImplementation *a0)
extern "C" Q_DECL_EXPORT
QGles2RenderTargetData *ritual_ZN22QGles2RenderTargetDataC1EP18QRhiImplementation(
    QRhiImplementation *a0) {
  return new QGles2RenderTargetData(a0);
}

//  bool QGles2RenderTargetData::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QGles2RenderTargetData7isValidEv(
    const QGles2RenderTargetData *self) {
  return self->isValid();
}

//  QGles2RenderTargetData::~QGles2RenderTargetData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGles2RenderTargetDataD1Ev(QGles2RenderTargetData *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)
#include <QtCore/qsize.h>

//  QGles2RenderTargetData::QGles2RenderTargetData(const
//      QGles2RenderTargetData &other)
extern "C" Q_DECL_EXPORT
QGles2RenderTargetData *ritual_ZN22QGles2RenderTargetDataC1ERKS_(
    const QGles2RenderTargetData *other) {
  return new QGles2RenderTargetData(*other);
}

//  reads the data member QGles2RenderPassDescriptor *
//      QGles2RenderTargetData::rp
extern "C" Q_DECL_EXPORT
QGles2RenderPassDescriptor *ritual_get_22QGles2RenderTargetData2rp(
    QGles2RenderTargetData *self) {
  return self->rp;
}

//  writes the data member QGles2RenderPassDescriptor *
//      QGles2RenderTargetData::rp
extern "C" Q_DECL_EXPORT
void ritual_set_22QGles2RenderTargetData2rp(
    QGles2RenderTargetData *self,
    QGles2RenderPassDescriptor *value) {
  self->rp = value;
}

//  reads the data member QSize QGles2RenderTargetData::pixelSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_22QGles2RenderTargetData9pixelSize(
    QGles2RenderTargetData *self) {
  return &self->pixelSize;
}

//  writes the data member QSize QGles2RenderTargetData::pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QGles2RenderTargetData9pixelSize(
    QGles2RenderTargetData *self,
    const QSize *value) {
  self->pixelSize = *value;
}

//  reads the data member float QGles2RenderTargetData::dpr
extern "C" Q_DECL_EXPORT
float ritual_get_22QGles2RenderTargetData3dpr(QGles2RenderTargetData *self) {
  return self->dpr;
}

//  writes the data member float QGles2RenderTargetData::dpr
extern "C" Q_DECL_EXPORT
void ritual_set_22QGles2RenderTargetData3dpr(
    QGles2RenderTargetData *self,
    float value) {
  self->dpr = value;
}

//  reads the data member int QGles2RenderTargetData::sampleCount
extern "C" Q_DECL_EXPORT
int ritual_get_22QGles2RenderTargetData11sampleCount(
    QGles2RenderTargetData *self) {
  return self->sampleCount;
}

//  writes the data member int QGles2RenderTargetData::sampleCount
extern "C" Q_DECL_EXPORT
void ritual_set_22QGles2RenderTargetData11sampleCount(
    QGles2RenderTargetData *self,
    int value) {
  self->sampleCount = value;
}

//  reads the data member int QGles2RenderTargetData::colorAttCount
extern "C" Q_DECL_EXPORT
int ritual_get_22QGles2RenderTargetData13colorAttCount(
    QGles2RenderTargetData *self) {
  return self->colorAttCount;
}

//  writes the data member int QGles2RenderTargetData::colorAttCount
extern "C" Q_DECL_EXPORT
void ritual_set_22QGles2RenderTargetData13colorAttCount(
    QGles2RenderTargetData *self,
    int value) {
  self->colorAttCount = value;
}

//  reads the data member int QGles2RenderTargetData::dsAttCount
extern "C" Q_DECL_EXPORT
int ritual_get_22QGles2RenderTargetData10dsAttCount(
    QGles2RenderTargetData *self) {
  return self->dsAttCount;
}

//  writes the data member int QGles2RenderTargetData::dsAttCount
extern "C" Q_DECL_EXPORT
void ritual_set_22QGles2RenderTargetData10dsAttCount(
    QGles2RenderTargetData *self,
    int value) {
  self->dsAttCount = value;
}

//  reads the data member bool QGles2RenderTargetData::srgbUpdateAndBlend
extern "C" Q_DECL_EXPORT
bool ritual_get_22QGles2RenderTargetData18srgbUpdateAndBlend(
    QGles2RenderTargetData *self) {
  return self->srgbUpdateAndBlend;
}

//  writes the data member bool QGles2RenderTargetData::srgbUpdateAndBlend
extern "C" Q_DECL_EXPORT
void ritual_set_22QGles2RenderTargetData18srgbUpdateAndBlend(
    QGles2RenderTargetData *self,
    bool value) {
  self->srgbUpdateAndBlend = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(opengl)

//  reads the data member std::optional<QRhiSwapChain::StereoTargetBuffer>
//      QGles2RenderTargetData::stereoTarget
extern "C" Q_DECL_EXPORT
long long *ritual_get_22QGles2RenderTargetData12stereoTarget(
    QGles2RenderTargetData *self) {
  static thread_local long long held;
  return [](const std::optional<QRhiSwapChain::StereoTargetBuffer> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->stereoTarget);
}

//  writes the data member std::optional<QRhiSwapChain::StereoTargetBuffer>
//      QGles2RenderTargetData::stereoTarget
extern "C" Q_DECL_EXPORT
void ritual_set_22QGles2RenderTargetData12stereoTarget(
    QGles2RenderTargetData *self,
    const long long *value) {
  self->stereoTarget = value ? std::optional<QRhiSwapChain::StereoTargetBuffer>(static_cast<QRhiSwapChain::StereoTargetBuffer>(*value)) : std::optional<QRhiSwapChain::StereoTargetBuffer>();
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QGles2RenderTargetData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGles2RenderTargetData() {
  return new QMetaType(QMetaType::fromType<QGles2RenderTargetData>());
}

#endif  // QT_CONFIG(opengl)
