//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi_platform.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl) || defined(Q_QDOC)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi_platform.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl) || defined(Q_QDOC)

//  the QMetaType of QRhiGles2NativeHandles, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiGles2NativeHandles() {
  return new QMetaType(QMetaType::fromType<QRhiGles2NativeHandles>());
}

#endif  // QT_CONFIG(opengl) || defined(Q_QDOC)
