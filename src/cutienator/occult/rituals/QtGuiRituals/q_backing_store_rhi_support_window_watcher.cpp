//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qbackingstorerhisupport_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qbackingstorerhisupport_p.h>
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

//  from src/gui/painting/qbackingstorerhisupport.cpp, line 196, as _ZN36QBackingStoreRhiSupportWindowWatcher11eventFilterEP7QObjectP6QEvent
inline bool QBackingStoreRhiSupportWindowWatcher::eventFilter(QObject *obj, QEvent *event)
{
    if (event->type() == QEvent::WindowAboutToChangeInternal
        || (event->type() == QEvent::PlatformSurface
            && static_cast<QPlatformSurfaceEvent *>(event)->surfaceEventType() == QPlatformSurfaceEvent::SurfaceAboutToBeDestroyed))
    {
        QWindow *window = qobject_cast<QWindow *>(obj);
        auto it = m_rhiSupport->m_swapchains.find(window);
        if (it != m_rhiSupport->m_swapchains.end()) {
            qCDebug(lcQpaBackingStore) << event << "received for" << window << "- cleaning up swapchain";
            auto data = *it;
            m_rhiSupport->m_swapchains.erase(it);
            data.reset(); // deletes 'this'
        }
    }
    return false;
}
//  -----------------------------------------------------------------------

//  QBackingStoreRhiSupportWindowWatcher::QBackingStoreRhiSupportWindowWatche
//      r(QBackingStoreRhiSupport *rhiSupport)
extern "C" Q_DECL_EXPORT
QBackingStoreRhiSupportWindowWatcher *ritual_ZN36QBackingStoreRhiSupportWindowWatcherC1EP23QBackingStoreRhiSupport(
    QBackingStoreRhiSupport *rhiSupport) {
  return new QBackingStoreRhiSupportWindowWatcher(rhiSupport);
}

//  bool QBackingStoreRhiSupportWindowWatcher::eventFilter(QObject *obj,
//      QEvent *ev)
extern "C" Q_DECL_EXPORT
bool ritual_ZN36QBackingStoreRhiSupportWindowWatcher11eventFilterEP7QObjectP6QEvent(
    QBackingStoreRhiSupportWindowWatcher *self,
    QObject *obj,
    QEvent *ev) {
  return self->eventFilter(obj, ev);
}

//  bool QBackingStoreRhiSupportWindowWatcher::eventFilter(QObject *obj,
//      QEvent *ev)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN36QBackingStoreRhiSupportWindowWatcher11eventFilterEP7QObjectP6QEvent(
    QBackingStoreRhiSupportWindowWatcher *self,
    QObject *obj,
    QEvent *ev) {
  return self->QBackingStoreRhiSupportWindowWatcher::eventFilter(obj, ev);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QBackingStoreRhiSupport *
//      QBackingStoreRhiSupportWindowWatcher::m_rhiSupport
extern "C" Q_DECL_EXPORT
QBackingStoreRhiSupport *ritual_get_36QBackingStoreRhiSupportWindowWatcher12m_rhiSupport(
    QBackingStoreRhiSupportWindowWatcher *self) {
  return self->m_rhiSupport;
}

//  writes the data member QBackingStoreRhiSupport *
//      QBackingStoreRhiSupportWindowWatcher::m_rhiSupport
extern "C" Q_DECL_EXPORT
void ritual_set_36QBackingStoreRhiSupportWindowWatcher12m_rhiSupport(
    QBackingStoreRhiSupportWindowWatcher *self,
    QBackingStoreRhiSupport *value) {
  self->m_rhiSupport = value;
}
