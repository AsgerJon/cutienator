//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgtexture_platform.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#if QT_CONFIG(opengl) || defined(Q_QDOC)
#include <QtQuick/QtQuick>
#include <QtQuick/qsgtexture_platform.h>
#include <QtCore/qmetatype.h>

//  QNativeInterface::QSGOpenGLTexture::TypeInfo::TypeInfo()
extern "C" Q_DECL_EXPORT
QNativeInterface::QSGOpenGLTexture::TypeInfo *ritual_ZN16QNativeInterface16QSGOpenGLTexture8TypeInfoC1Ev() {
  return new QNativeInterface::QSGOpenGLTexture::TypeInfo();
}

//  QNativeInterface::QSGOpenGLTexture::TypeInfo::TypeInfo(const
//      QNativeInterface::QSGOpenGLTexture::TypeInfo &other)
extern "C" Q_DECL_EXPORT
QNativeInterface::QSGOpenGLTexture::TypeInfo *ritual_ZN16QNativeInterface16QSGOpenGLTexture8TypeInfoC1ERKS1_(
    const QNativeInterface::QSGOpenGLTexture::TypeInfo *other) {
  return new QNativeInterface::QSGOpenGLTexture::TypeInfo(*other);
}

//  QNativeInterface::QSGOpenGLTexture::TypeInfo::~TypeInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface16QSGOpenGLTexture8TypeInfoD1Ev(
    QNativeInterface::QSGOpenGLTexture::TypeInfo *self) {
  delete self;
}

//  the QMetaType of QNativeInterface::QSGOpenGLTexture::TypeInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeInterface_QSGOpenGLTexture_TypeInfo() {
  return new QMetaType(QMetaType::fromType<QNativeInterface::QSGOpenGLTexture::TypeInfo>());
}

#endif  // QT_CONFIG(opengl) || defined(Q_QDOC)
