//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformopenglcontext.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_OPENGL)
#if QT_CONFIG(xcb_glx_plugin)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformopenglcontext.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QNativeInterface::Private::QGLXIntegration::TypeInfo::TypeInfo()
extern "C" Q_DECL_EXPORT
QNativeInterface::Private::QGLXIntegration::TypeInfo *ritual_ZN16QNativeInterface7Private15QGLXIntegration8TypeInfoC1Ev() {
  return new QNativeInterface::Private::QGLXIntegration::TypeInfo();
}

#endif  // QT_CONFIG(xcb_glx_plugin)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_OPENGL)
#if QT_CONFIG(xcb_glx_plugin)

//  QNativeInterface::Private::QGLXIntegration::TypeInfo::~TypeInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface7Private15QGLXIntegration8TypeInfoD1Ev(
    QNativeInterface::Private::QGLXIntegration::TypeInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(xcb_glx_plugin)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if QT_CONFIG(xcb_glx_plugin)

//  the QMetaType of QNativeInterface::Private::QGLXIntegration::TypeInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeInterface_Private_QGLXIntegration_TypeInfo() {
  return new QMetaType(QMetaType::fromType<QNativeInterface::Private::QGLXIntegration::TypeInfo>());
}

#endif  // QT_CONFIG(xcb_glx_plugin)
#endif  // !defined(QT_NO_OPENGL)
