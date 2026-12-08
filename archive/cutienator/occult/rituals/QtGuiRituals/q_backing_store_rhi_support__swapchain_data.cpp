//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qbackingstorerhisupport_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qbackingstorerhisupport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qbackingstorerhisupport_p.h>
#include <QtGui/qpa/qplatformintegration.h>
#include <QtGui/private/qguiapplication_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/qoffscreensurface.h>
#include <QtGui/private/qopenglcontext_p.h>
#endif
#if QT_CONFIG(vulkan)
#include <QtGui/private/qvulkandefaultinstance_p.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/painting/qbackingstorerhisupport.cpp, line 25, as _ZN23QBackingStoreRhiSupport13SwapchainData5resetEv
inline void QBackingStoreRhiSupport::SwapchainData::reset()
{
    delete swapchain;
    delete renderPassDescriptor;
    delete windowWatcher;
    *this = {};
}
//  -----------------------------------------------------------------------

//  void QBackingStoreRhiSupport::SwapchainData::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBackingStoreRhiSupport13SwapchainData5resetEv(
    QBackingStoreRhiSupport::SwapchainData *self) {
  self->reset();
}

//  QBackingStoreRhiSupport::SwapchainData::SwapchainData()
extern "C" Q_DECL_EXPORT
QBackingStoreRhiSupport::SwapchainData *ritual_ZN23QBackingStoreRhiSupport13SwapchainDataC1Ev() {
  return new QBackingStoreRhiSupport::SwapchainData();
}

//  reads the data member QRhiSwapChain *
//      QBackingStoreRhiSupport::SwapchainData::swapchain
extern "C" Q_DECL_EXPORT
QRhiSwapChain *ritual_get_23QBackingStoreRhiSupport13SwapchainData9swapchain(
    QBackingStoreRhiSupport::SwapchainData *self) {
  return self->swapchain;
}

//  writes the data member QRhiSwapChain *
//      QBackingStoreRhiSupport::SwapchainData::swapchain
extern "C" Q_DECL_EXPORT
void ritual_set_23QBackingStoreRhiSupport13SwapchainData9swapchain(
    QBackingStoreRhiSupport::SwapchainData *self,
    QRhiSwapChain *value) {
  self->swapchain = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      QBackingStoreRhiSupport::SwapchainData::renderPassDescriptor
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_23QBackingStoreRhiSupport13SwapchainData20renderPassDescriptor(
    QBackingStoreRhiSupport::SwapchainData *self) {
  return self->renderPassDescriptor;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QBackingStoreRhiSupport::SwapchainData::renderPassDescriptor
extern "C" Q_DECL_EXPORT
void ritual_set_23QBackingStoreRhiSupport13SwapchainData20renderPassDescriptor(
    QBackingStoreRhiSupport::SwapchainData *self,
    QRhiRenderPassDescriptor *value) {
  self->renderPassDescriptor = value;
}

//  reads the data member QObject *
//      QBackingStoreRhiSupport::SwapchainData::windowWatcher
extern "C" Q_DECL_EXPORT
QObject *ritual_get_23QBackingStoreRhiSupport13SwapchainData13windowWatcher(
    QBackingStoreRhiSupport::SwapchainData *self) {
  return self->windowWatcher;
}

//  writes the data member QObject *
//      QBackingStoreRhiSupport::SwapchainData::windowWatcher
extern "C" Q_DECL_EXPORT
void ritual_set_23QBackingStoreRhiSupport13SwapchainData13windowWatcher(
    QBackingStoreRhiSupport::SwapchainData *self,
    QObject *value) {
  self->windowWatcher = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QBackingStoreRhiSupport::SwapchainData::~SwapchainData()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBackingStoreRhiSupport13SwapchainDataD1Ev(
    QBackingStoreRhiSupport::SwapchainData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBackingStoreRhiSupport::SwapchainData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBackingStoreRhiSupport_SwapchainData() {
  return new QMetaType(QMetaType::fromType<QBackingStoreRhiSupport::SwapchainData>());
}
