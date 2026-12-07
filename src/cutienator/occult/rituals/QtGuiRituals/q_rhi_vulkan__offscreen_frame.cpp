//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file stands under
//  '__has_include(<vulkan/vulkan.h>)' as well as 'QT_CONFIG(vulkan)',
//  as Qt's 'qvulkaninstance.h' checks it, because 'qrhivulkan_p.h'
//  needs Vulkan's 'vulkan/vulkan.h', missing on a machine without
//  Vulkan's headers. Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#include <QtGui/qpa/qplatformvulkaninstance.h>
#include <QtCore/qmath.h>
#include <QtGui/qwindow.h>
#include <QtGui/private/qvulkandefaultinstance_p.h>
#include <QtCore/q20memory.h>
#include <optional>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/rhi/qrhivulkan.cpp, line 9073, as _ZN16QVkCommandBufferC1EP18QRhiImplementation
inline QVkCommandBuffer::QVkCommandBuffer(QRhiImplementation *rhi)
    : QRhiCommandBuffer(rhi)
{
    resetState();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9079, as _ZN16QVkCommandBufferD1Ev
inline QVkCommandBuffer::~QVkCommandBuffer()
{
    destroy();
}

//  from src/gui/rhi/qrhivulkan.cpp, line 9084, as _ZN16QVkCommandBuffer7destroyEv
inline void QVkCommandBuffer::destroy()
{
    // nothing to do here, cb is not owned by us
}
//  -----------------------------------------------------------------------

//  QRhiVulkan::OffscreenFrame::~OffscreenFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan14OffscreenFrameD1Ev(
    QRhiVulkan::OffscreenFrame *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#if QT_CONFIG(vulkan)

//  QRhiVulkan::OffscreenFrame::OffscreenFrame(const
//      QRhiVulkan::OffscreenFrame &other)
extern "C" Q_DECL_EXPORT
QRhiVulkan::OffscreenFrame *ritual_ZN10QRhiVulkan14OffscreenFrameC1ERKS0_(
    const QRhiVulkan::OffscreenFrame *other) {
  return new QRhiVulkan::OffscreenFrame(*other);
}

//  reads the data member bool QRhiVulkan::OffscreenFrame::active
extern "C" Q_DECL_EXPORT
bool ritual_get_10QRhiVulkan14OffscreenFrame6active(
    QRhiVulkan::OffscreenFrame *self) {
  return self->active;
}

//  writes the data member bool QRhiVulkan::OffscreenFrame::active
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan14OffscreenFrame6active(
    QRhiVulkan::OffscreenFrame *self,
    bool value) {
  self->active = value;
}

#endif  // QT_CONFIG(vulkan)
#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#if QT_CONFIG(vulkan)

//  QRhiVulkan::OffscreenFrame::OffscreenFrame(QRhiImplementation *rhi)
extern "C" Q_DECL_EXPORT
QRhiVulkan::OffscreenFrame *ritual_ZN10QRhiVulkan14OffscreenFrameC1EP18QRhiImplementation(
    QRhiImplementation *rhi) {
  return new QRhiVulkan::OffscreenFrame(rhi);
}

#endif  // QT_CONFIG(vulkan)
#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QRhiVulkan::OffscreenFrame, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVulkan_OffscreenFrame() {
  return new QMetaType(QMetaType::fromType<QRhiVulkan::OffscreenFrame>());
}

#endif  // QT_CONFIG(vulkan)
