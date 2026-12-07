//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file stands also under
//  '__has_include(<vulkan/vulkan.h>)', as Qt's 'qvulkaninstance.h' does,
//  because 'qrhivulkan_p.h' cannot compile on a machine without the
//  headers of Vulkan. Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiVulkan::TextureReadback::~TextureReadback()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan15TextureReadbackD1Ev(
    QRhiVulkan::TextureReadback *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qrect.h>

//  QRhiVulkan::TextureReadback::TextureReadback()
extern "C" Q_DECL_EXPORT
QRhiVulkan::TextureReadback *ritual_ZN10QRhiVulkan15TextureReadbackC1Ev() {
  return new QRhiVulkan::TextureReadback();
}

//  QRhiVulkan::TextureReadback::TextureReadback(const
//      QRhiVulkan::TextureReadback &other)
extern "C" Q_DECL_EXPORT
QRhiVulkan::TextureReadback *ritual_ZN10QRhiVulkan15TextureReadbackC1ERKS0_(
    const QRhiVulkan::TextureReadback *other) {
  return new QRhiVulkan::TextureReadback(*other);
}

//  reads the data member int QRhiVulkan::TextureReadback::activeFrameSlot
extern "C" Q_DECL_EXPORT
int ritual_get_10QRhiVulkan15TextureReadback15activeFrameSlot(
    QRhiVulkan::TextureReadback *self) {
  return self->activeFrameSlot;
}

//  writes the data member int QRhiVulkan::TextureReadback::activeFrameSlot
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan15TextureReadback15activeFrameSlot(
    QRhiVulkan::TextureReadback *self,
    int value) {
  self->activeFrameSlot = value;
}

//  reads the data member QRhiReadbackDescription
//      QRhiVulkan::TextureReadback::desc
extern "C" Q_DECL_EXPORT
QRhiReadbackDescription *ritual_get_10QRhiVulkan15TextureReadback4desc(
    QRhiVulkan::TextureReadback *self) {
  return &self->desc;
}

//  writes the data member QRhiReadbackDescription
//      QRhiVulkan::TextureReadback::desc
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan15TextureReadback4desc(
    QRhiVulkan::TextureReadback *self,
    const QRhiReadbackDescription *value) {
  self->desc = *value;
}

//  reads the data member QRhiReadbackResult *
//      QRhiVulkan::TextureReadback::result
extern "C" Q_DECL_EXPORT
QRhiReadbackResult *ritual_get_10QRhiVulkan15TextureReadback6result(
    QRhiVulkan::TextureReadback *self) {
  return self->result;
}

//  writes the data member QRhiReadbackResult *
//      QRhiVulkan::TextureReadback::result
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan15TextureReadback6result(
    QRhiVulkan::TextureReadback *self,
    QRhiReadbackResult *value) {
  self->result = value;
}

//  reads the data member VkBuffer QRhiVulkan::TextureReadback::stagingBuf
extern "C" Q_DECL_EXPORT
VkBuffer ritual_get_10QRhiVulkan15TextureReadback10stagingBuf(
    QRhiVulkan::TextureReadback *self) {
  return self->stagingBuf;
}

//  writes the data member VkBuffer QRhiVulkan::TextureReadback::stagingBuf
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan15TextureReadback10stagingBuf(
    QRhiVulkan::TextureReadback *self,
    VkBuffer value) {
  self->stagingBuf = value;
}

//  reads the data member QVkAlloc QRhiVulkan::TextureReadback::stagingAlloc
extern "C" Q_DECL_EXPORT
QVkAlloc ritual_get_10QRhiVulkan15TextureReadback12stagingAlloc(
    QRhiVulkan::TextureReadback *self) {
  return self->stagingAlloc;
}

//  writes the data member QVkAlloc QRhiVulkan::TextureReadback::stagingAlloc
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan15TextureReadback12stagingAlloc(
    QRhiVulkan::TextureReadback *self,
    QVkAlloc value) {
  self->stagingAlloc = value;
}

//  reads the data member quint32 QRhiVulkan::TextureReadback::byteSize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_10QRhiVulkan15TextureReadback8byteSize(
    QRhiVulkan::TextureReadback *self) {
  return self->byteSize;
}

//  writes the data member quint32 QRhiVulkan::TextureReadback::byteSize
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan15TextureReadback8byteSize(
    QRhiVulkan::TextureReadback *self,
    quint32 value) {
  self->byteSize = value;
}

//  reads the data member QRect QRhiVulkan::TextureReadback::rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_10QRhiVulkan15TextureReadback4rect(
    QRhiVulkan::TextureReadback *self) {
  return &self->rect;
}

//  writes the data member QRect QRhiVulkan::TextureReadback::rect
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan15TextureReadback4rect(
    QRhiVulkan::TextureReadback *self,
    const QRect *value) {
  self->rect = *value;
}

//  reads the data member QRhiTexture::Format
//      QRhiVulkan::TextureReadback::format
extern "C" Q_DECL_EXPORT
QRhiTexture::Format ritual_get_10QRhiVulkan15TextureReadback6format(
    QRhiVulkan::TextureReadback *self) {
  return self->format;
}

//  writes the data member QRhiTexture::Format
//      QRhiVulkan::TextureReadback::format
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan15TextureReadback6format(
    QRhiVulkan::TextureReadback *self,
    QRhiTexture::Format value) {
  self->format = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QRhiVulkan::TextureReadback, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVulkan_TextureReadback() {
  return new QMetaType(QMetaType::fromType<QRhiVulkan::TextureReadback>());
}

#endif  // QT_CONFIG(vulkan)
