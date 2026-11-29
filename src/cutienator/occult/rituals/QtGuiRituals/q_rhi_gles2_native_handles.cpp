//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi_platform.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl) || defined(Q_QDOC)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/rhi/qrhi_platform.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiGles2NativeHandles::~QRhiGles2NativeHandles()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRhiGles2NativeHandlesD1Ev(QRhiGles2NativeHandles *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl) || defined(Q_QDOC)

//  QRhiGles2NativeHandles::QRhiGles2NativeHandles()
extern "C" Q_DECL_EXPORT
QRhiGles2NativeHandles *ritual_ZN22QRhiGles2NativeHandlesC1Ev() {
  return new QRhiGles2NativeHandles();
}

//  QRhiGles2NativeHandles::QRhiGles2NativeHandles(const
//      QRhiGles2NativeHandles &other)
extern "C" Q_DECL_EXPORT
QRhiGles2NativeHandles *ritual_ZN22QRhiGles2NativeHandlesC1ERKS_(
    const QRhiGles2NativeHandles *other) {
  return new QRhiGles2NativeHandles(*other);
}

//  reads the data member QOpenGLContext * QRhiGles2NativeHandles::context
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_get_22QRhiGles2NativeHandles7context(
    QRhiGles2NativeHandles *self) {
  return self->context;
}

//  writes the data member QOpenGLContext * QRhiGles2NativeHandles::context
extern "C" Q_DECL_EXPORT
void ritual_set_22QRhiGles2NativeHandles7context(
    QRhiGles2NativeHandles *self,
    QOpenGLContext *value) {
  self->context = value;
}

#endif  // QT_CONFIG(opengl) || defined(Q_QDOC)
