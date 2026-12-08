//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0. Edited by hand
//  on 2026-11-25: everything after the global includes stands also
//  under '__has_include(<vulkan/vulkan.h>)', the check Qt's
//  'qvulkaninstance.h' makes, because without Vulkan's headers Qt
//  declares none of the Vulkan types ('VkBuffer' and the rest) that
//  'qrhivulkan_p.h' uses. Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVkRenderTargetData::~QVkRenderTargetData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QVkRenderTargetDataD1Ev(QVkRenderTargetData *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtCore/qsize.h>

//  QVkRenderTargetData::QVkRenderTargetData()
extern "C" Q_DECL_EXPORT
QVkRenderTargetData *ritual_ZN19QVkRenderTargetDataC1Ev() {
  return new QVkRenderTargetData();
}

//  QVkRenderTargetData::QVkRenderTargetData(const QVkRenderTargetData
//      &other)
extern "C" Q_DECL_EXPORT
QVkRenderTargetData *ritual_ZN19QVkRenderTargetDataC1ERKS_(
    const QVkRenderTargetData *other) {
  return new QVkRenderTargetData(*other);
}

//  reads the data member VkFramebuffer QVkRenderTargetData::fb
extern "C" Q_DECL_EXPORT
VkFramebuffer ritual_get_19QVkRenderTargetData2fb(
    QVkRenderTargetData *self) {
  return self->fb;
}

//  writes the data member VkFramebuffer QVkRenderTargetData::fb
extern "C" Q_DECL_EXPORT
void ritual_set_19QVkRenderTargetData2fb(
    QVkRenderTargetData *self,
    VkFramebuffer value) {
  self->fb = value;
}

//  reads the data member QVkRenderPassDescriptor * QVkRenderTargetData::rp
extern "C" Q_DECL_EXPORT
QVkRenderPassDescriptor *ritual_get_19QVkRenderTargetData2rp(
    QVkRenderTargetData *self) {
  return self->rp;
}

//  writes the data member QVkRenderPassDescriptor * QVkRenderTargetData::rp
extern "C" Q_DECL_EXPORT
void ritual_set_19QVkRenderTargetData2rp(
    QVkRenderTargetData *self,
    QVkRenderPassDescriptor *value) {
  self->rp = value;
}

//  reads the data member QSize QVkRenderTargetData::pixelSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_19QVkRenderTargetData9pixelSize(
    QVkRenderTargetData *self) {
  return &self->pixelSize;
}

//  writes the data member QSize QVkRenderTargetData::pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_19QVkRenderTargetData9pixelSize(
    QVkRenderTargetData *self,
    const QSize *value) {
  self->pixelSize = *value;
}

//  reads the data member float QVkRenderTargetData::dpr
extern "C" Q_DECL_EXPORT
float ritual_get_19QVkRenderTargetData3dpr(QVkRenderTargetData *self) {
  return self->dpr;
}

//  writes the data member float QVkRenderTargetData::dpr
extern "C" Q_DECL_EXPORT
void ritual_set_19QVkRenderTargetData3dpr(
    QVkRenderTargetData *self,
    float value) {
  self->dpr = value;
}

//  reads the data member int QVkRenderTargetData::sampleCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QVkRenderTargetData11sampleCount(
    QVkRenderTargetData *self) {
  return self->sampleCount;
}

//  writes the data member int QVkRenderTargetData::sampleCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QVkRenderTargetData11sampleCount(
    QVkRenderTargetData *self,
    int value) {
  self->sampleCount = value;
}

//  reads the data member int QVkRenderTargetData::colorAttCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QVkRenderTargetData13colorAttCount(
    QVkRenderTargetData *self) {
  return self->colorAttCount;
}

//  writes the data member int QVkRenderTargetData::colorAttCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QVkRenderTargetData13colorAttCount(
    QVkRenderTargetData *self,
    int value) {
  self->colorAttCount = value;
}

//  reads the data member int QVkRenderTargetData::dsAttCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QVkRenderTargetData10dsAttCount(QVkRenderTargetData *self) {
  return self->dsAttCount;
}

//  writes the data member int QVkRenderTargetData::dsAttCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QVkRenderTargetData10dsAttCount(
    QVkRenderTargetData *self,
    int value) {
  self->dsAttCount = value;
}

//  reads the data member int QVkRenderTargetData::resolveAttCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QVkRenderTargetData15resolveAttCount(
    QVkRenderTargetData *self) {
  return self->resolveAttCount;
}

//  writes the data member int QVkRenderTargetData::resolveAttCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QVkRenderTargetData15resolveAttCount(
    QVkRenderTargetData *self,
    int value) {
  self->resolveAttCount = value;
}

//  reads the data member int QVkRenderTargetData::dsResolveAttCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QVkRenderTargetData17dsResolveAttCount(
    QVkRenderTargetData *self) {
  return self->dsResolveAttCount;
}

//  writes the data member int QVkRenderTargetData::dsResolveAttCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QVkRenderTargetData17dsResolveAttCount(
    QVkRenderTargetData *self,
    int value) {
  self->dsResolveAttCount = value;
}

//  reads the data member int QVkRenderTargetData::shadingRateAttCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QVkRenderTargetData19shadingRateAttCount(
    QVkRenderTargetData *self) {
  return self->shadingRateAttCount;
}

//  writes the data member int QVkRenderTargetData::shadingRateAttCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QVkRenderTargetData19shadingRateAttCount(
    QVkRenderTargetData *self,
    int value) {
  self->shadingRateAttCount = value;
}

//  reads the data member int QVkRenderTargetData::multiViewCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QVkRenderTargetData14multiViewCount(
    QVkRenderTargetData *self) {
  return self->multiViewCount;
}

//  writes the data member int QVkRenderTargetData::multiViewCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QVkRenderTargetData14multiViewCount(
    QVkRenderTargetData *self,
    int value) {
  self->multiViewCount = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkRenderTargetData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkRenderTargetData() {
  return new QMetaType(QMetaType::fromType<QVkRenderTargetData>());
}

#endif  // QT_CONFIG(vulkan)
