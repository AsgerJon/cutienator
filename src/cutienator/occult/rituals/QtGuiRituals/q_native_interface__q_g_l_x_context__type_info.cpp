//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qopenglcontext_platform.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#if QT_CONFIG(xcb_glx_plugin) || defined(Q_QDOC)
#include <QtGui/qopenglcontext.h>

//  QNativeInterface::QGLXContext::TypeInfo::TypeInfo()
extern "C" Q_DECL_EXPORT
QNativeInterface::QGLXContext::TypeInfo *ritual_ZN16QNativeInterface11QGLXContext8TypeInfoC1Ev() {
  return new QNativeInterface::QGLXContext::TypeInfo();
}

#endif  // QT_CONFIG(xcb_glx_plugin) || defined(Q_QDOC)
#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#if QT_CONFIG(xcb_glx_plugin) || defined(Q_QDOC)

//  QNativeInterface::QGLXContext::TypeInfo::~TypeInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface11QGLXContext8TypeInfoD1Ev(
    QNativeInterface::QGLXContext::TypeInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(xcb_glx_plugin) || defined(Q_QDOC)
#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#if QT_CONFIG(xcb_glx_plugin) || defined(Q_QDOC)

//  the QMetaType of QNativeInterface::QGLXContext::TypeInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeInterface_QGLXContext_TypeInfo() {
  return new QMetaType(QMetaType::fromType<QNativeInterface::QGLXContext::TypeInfo>());
}

#endif  // QT_CONFIG(xcb_glx_plugin) || defined(Q_QDOC)
#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)
