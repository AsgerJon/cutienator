//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgtexture_platform.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#if QT_CONFIG(opengl) || defined(Q_QDOC)
#include <QtQuick/QtQuick>
#include <QtQuick/qsgtexture_platform.h>

//  QNativeInterface::QSGOpenGLTexture::TypeInfo::TypeInfo()
extern "C" Q_DECL_EXPORT
QNativeInterface::QSGOpenGLTexture::TypeInfo *ritual_ZN16QNativeInterface16QSGOpenGLTexture8TypeInfoC1Ev() {
  return new QNativeInterface::QSGOpenGLTexture::TypeInfo();
}

#endif  // QT_CONFIG(opengl) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(opengl) || defined(Q_QDOC)

//  QNativeInterface::QSGOpenGLTexture::TypeInfo::~TypeInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface16QSGOpenGLTexture8TypeInfoD1Ev(
    QNativeInterface::QSGOpenGLTexture::TypeInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl) || defined(Q_QDOC)

//  the QMetaType of QNativeInterface::QSGOpenGLTexture::TypeInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeInterface_QSGOpenGLTexture_TypeInfo() {
  return new QMetaType(QMetaType::fromType<QNativeInterface::QSGOpenGLTexture::TypeInfo>());
}

#endif  // QT_CONFIG(opengl) || defined(Q_QDOC)
