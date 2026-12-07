//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickwindow_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/qquickwindow.h>
#include <QtQuick/private/qquickwindow_p.h>
#include <QtQuick/qquickitem.h>
#include <QtQuick/private/qquickitem_p.h>
#include <QtQuick/private/qquickevents_p_p.h>
#include <QtQuick/private/qquickmousearea_p.h>
#include <QtQuick/private/qquickwindowcontainer_p.h>
#include <QtQuick/private/qquicksafearea_p.h>
#include <QtQuick/private/qsgrenderer_p.h>
#include <QtQuick/private/qsgplaintexture_p.h>
#include <QtQuick/private/qquickpointerhandler_p.h>
#include <QtQuick/private/qquickpointerhandler_p_p.h>
#include <QtQuick/private/qquicktaphandler_p.h>
#include <QtQuick/private/qsgnode_p.h>
#include <QtQuick/private/qsgrenderloop_p.h>
#include <QtQuick/private/qsgrhisupport_p.h>
#include <QtQuick/private/qquickrendercontrol_p.h>
#include <QtQuick/private/qquickanimatorcontroller_p.h>
#include <QtQuick/private/qquickprofiler_p.h>
#include <QtQuick/private/qquicktextinterface_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtCore/private/qabstractanimation_p.h>
#include <QtGui/qpainter.h>
#include <QtGui/qevent.h>
#include <QtGui/qmatrix4x4.h>
#include <QtGui/private/qevent_p.h>
#include <QtGui/private/qpointingdevice_p.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/qabstractanimation.h>
#include <QtCore/QLibraryInfo>
#include <QtCore/QRunnable>
#include <QtQml/qqmlincubator.h>
#include <QtQml/qqmlinfo.h>
#include <QtQml/private/qqmlmetatype_p.h>
#include <QtQuick/private/qquickpixmap_p.h>
#include <QtQml/private/qqmldebugserviceinterfaces_p.h>
#include <QtQml/private/qqmldebugconnector_p.h>
#include <QtQuick/private/qsgdefaultrendercontext_p.h>
#include <QtQuick/private/qsgsoftwarerenderer_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qopengl_p.h>
#include <QtGui/QOpenGLContext>
#endif
#ifndef QT_NO_DEBUG_STREAM
#include <QtCore/private/qdebug_p.h>
#endif
#include <QtCore/qpointer.h>
#include <QtGui/rhi/qrhi.h>
#include <algorithm>
#include <utility>
#include <mutex>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/items/qquickwindow.cpp, line 481, as _ZN24QQuickWindowRenderTarget15ImplicitBuffers5resetEP4QRhi
inline void QQuickWindowRenderTarget::ImplicitBuffers::reset(QRhi *rhi)
{
    if (rhi) {
        delete depthStencil;
        delete depthStencilTexture;
        delete multisampleTexture;
    }
    *this = {};
}
//  -----------------------------------------------------------------------

//  void QQuickWindowRenderTarget::ImplicitBuffers::reset(QRhi *rhi)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickWindowRenderTarget15ImplicitBuffers5resetEP4QRhi(
    QQuickWindowRenderTarget::ImplicitBuffers *self,
    QRhi *rhi) {
  self->reset(rhi);
}

//  QQuickWindowRenderTarget::ImplicitBuffers::~ImplicitBuffers()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickWindowRenderTarget15ImplicitBuffersD1Ev(
    QQuickWindowRenderTarget::ImplicitBuffers *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickWindowRenderTarget::ImplicitBuffers::ImplicitBuffers()
extern "C" Q_DECL_EXPORT
QQuickWindowRenderTarget::ImplicitBuffers *ritual_ZN24QQuickWindowRenderTarget15ImplicitBuffersC1Ev() {
  return new QQuickWindowRenderTarget::ImplicitBuffers();
}

//  QQuickWindowRenderTarget::ImplicitBuffers::ImplicitBuffers(const
//      QQuickWindowRenderTarget::ImplicitBuffers &other)
extern "C" Q_DECL_EXPORT
QQuickWindowRenderTarget::ImplicitBuffers *ritual_ZN24QQuickWindowRenderTarget15ImplicitBuffersC1ERKS0_(
    const QQuickWindowRenderTarget::ImplicitBuffers *other) {
  return new QQuickWindowRenderTarget::ImplicitBuffers(*other);
}

//  reads the data member QRhiRenderBuffer *
//      QQuickWindowRenderTarget::ImplicitBuffers::depthStencil
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_24QQuickWindowRenderTarget15ImplicitBuffers12depthStencil(
    QQuickWindowRenderTarget::ImplicitBuffers *self) {
  return self->depthStencil;
}

//  writes the data member QRhiRenderBuffer *
//      QQuickWindowRenderTarget::ImplicitBuffers::depthStencil
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickWindowRenderTarget15ImplicitBuffers12depthStencil(
    QQuickWindowRenderTarget::ImplicitBuffers *self,
    QRhiRenderBuffer *value) {
  self->depthStencil = value;
}

//  reads the data member QRhiTexture *
//      QQuickWindowRenderTarget::ImplicitBuffers::depthStencilTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_24QQuickWindowRenderTarget15ImplicitBuffers19depthStencilTexture(
    QQuickWindowRenderTarget::ImplicitBuffers *self) {
  return self->depthStencilTexture;
}

//  writes the data member QRhiTexture *
//      QQuickWindowRenderTarget::ImplicitBuffers::depthStencilTexture
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickWindowRenderTarget15ImplicitBuffers19depthStencilTexture(
    QQuickWindowRenderTarget::ImplicitBuffers *self,
    QRhiTexture *value) {
  self->depthStencilTexture = value;
}

//  reads the data member QRhiTexture *
//      QQuickWindowRenderTarget::ImplicitBuffers::multisampleTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_24QQuickWindowRenderTarget15ImplicitBuffers18multisampleTexture(
    QQuickWindowRenderTarget::ImplicitBuffers *self) {
  return self->multisampleTexture;
}

//  writes the data member QRhiTexture *
//      QQuickWindowRenderTarget::ImplicitBuffers::multisampleTexture
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickWindowRenderTarget15ImplicitBuffers18multisampleTexture(
    QQuickWindowRenderTarget::ImplicitBuffers *self,
    QRhiTexture *value) {
  self->multisampleTexture = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickWindowRenderTarget::ImplicitBuffers, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickWindowRenderTarget_ImplicitBuffers() {
  return new QMetaType(QMetaType::fromType<QQuickWindowRenderTarget::ImplicitBuffers>());
}
