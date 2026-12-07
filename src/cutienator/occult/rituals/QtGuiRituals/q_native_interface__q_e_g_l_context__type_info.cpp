//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qopenglcontext_platform.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#if QT_CONFIG(egl) || defined(Q_QDOC)
#include <QtGui/qopenglcontext.h>

//  QNativeInterface::QEGLContext::TypeInfo::TypeInfo()
extern "C" Q_DECL_EXPORT
QNativeInterface::QEGLContext::TypeInfo *ritual_ZN16QNativeInterface11QEGLContext8TypeInfoC1Ev() {
  return new QNativeInterface::QEGLContext::TypeInfo();
}

#endif  // QT_CONFIG(egl) || defined(Q_QDOC)
#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#if QT_CONFIG(egl) || defined(Q_QDOC)

//  QNativeInterface::QEGLContext::TypeInfo::~TypeInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface11QEGLContext8TypeInfoD1Ev(
    QNativeInterface::QEGLContext::TypeInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(egl) || defined(Q_QDOC)
#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#if QT_CONFIG(egl) || defined(Q_QDOC)

//  the QMetaType of QNativeInterface::QEGLContext::TypeInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeInterface_QEGLContext_TypeInfo() {
  return new QMetaType(QMetaType::fromType<QNativeInterface::QEGLContext::TypeInfo>());
}

#endif  // QT_CONFIG(egl) || defined(Q_QDOC)
#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)
