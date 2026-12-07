//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the file stands under
//  '__has_include(<vulkan/vulkan.h>)' as well, as Qt's 'qvulkaninstance.h'
//  does, because 'qrhivulkan_p.h' names Vulkan's types ('VkBuffer') and a
//  machine with Qt built for Vulkan may lack Vulkan's headers. Kept as it
//  is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiVulkan::BufferReadback::~BufferReadback()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan14BufferReadbackD1Ev(
    QRhiVulkan::BufferReadback *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QRhiVulkan::BufferReadback::BufferReadback()
extern "C" Q_DECL_EXPORT
QRhiVulkan::BufferReadback *ritual_ZN10QRhiVulkan14BufferReadbackC1Ev() {
  return new QRhiVulkan::BufferReadback();
}

//  QRhiVulkan::BufferReadback::BufferReadback(const
//      QRhiVulkan::BufferReadback &other)
extern "C" Q_DECL_EXPORT
QRhiVulkan::BufferReadback *ritual_ZN10QRhiVulkan14BufferReadbackC1ERKS0_(
    const QRhiVulkan::BufferReadback *other) {
  return new QRhiVulkan::BufferReadback(*other);
}

//  reads the data member int QRhiVulkan::BufferReadback::activeFrameSlot
extern "C" Q_DECL_EXPORT
int ritual_get_10QRhiVulkan14BufferReadback15activeFrameSlot(
    QRhiVulkan::BufferReadback *self) {
  return self->activeFrameSlot;
}

//  writes the data member int QRhiVulkan::BufferReadback::activeFrameSlot
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan14BufferReadback15activeFrameSlot(
    QRhiVulkan::BufferReadback *self,
    int value) {
  self->activeFrameSlot = value;
}

//  reads the data member QRhiReadbackResult *
//      QRhiVulkan::BufferReadback::result
extern "C" Q_DECL_EXPORT
QRhiReadbackResult *ritual_get_10QRhiVulkan14BufferReadback6result(
    QRhiVulkan::BufferReadback *self) {
  return self->result;
}

//  writes the data member QRhiReadbackResult *
//      QRhiVulkan::BufferReadback::result
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan14BufferReadback6result(
    QRhiVulkan::BufferReadback *self,
    QRhiReadbackResult *value) {
  self->result = value;
}

//  reads the data member quint32 QRhiVulkan::BufferReadback::byteSize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_10QRhiVulkan14BufferReadback8byteSize(
    QRhiVulkan::BufferReadback *self) {
  return self->byteSize;
}

//  writes the data member quint32 QRhiVulkan::BufferReadback::byteSize
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan14BufferReadback8byteSize(
    QRhiVulkan::BufferReadback *self,
    quint32 value) {
  self->byteSize = value;
}

//  reads the data member VkBuffer QRhiVulkan::BufferReadback::stagingBuf
extern "C" Q_DECL_EXPORT
VkBuffer ritual_get_10QRhiVulkan14BufferReadback10stagingBuf(
    QRhiVulkan::BufferReadback *self) {
  return self->stagingBuf;
}

//  writes the data member VkBuffer QRhiVulkan::BufferReadback::stagingBuf
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan14BufferReadback10stagingBuf(
    QRhiVulkan::BufferReadback *self,
    VkBuffer value) {
  self->stagingBuf = value;
}

//  reads the data member QVkAlloc QRhiVulkan::BufferReadback::stagingAlloc
extern "C" Q_DECL_EXPORT
QVkAlloc ritual_get_10QRhiVulkan14BufferReadback12stagingAlloc(
    QRhiVulkan::BufferReadback *self) {
  return self->stagingAlloc;
}

//  writes the data member QVkAlloc QRhiVulkan::BufferReadback::stagingAlloc
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan14BufferReadback12stagingAlloc(
    QRhiVulkan::BufferReadback *self,
    QVkAlloc value) {
  self->stagingAlloc = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QRhiVulkan::BufferReadback, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVulkan_BufferReadback() {
  return new QMetaType(QMetaType::fromType<QRhiVulkan::BufferReadback>());
}

#endif  // QT_CONFIG(vulkan)
