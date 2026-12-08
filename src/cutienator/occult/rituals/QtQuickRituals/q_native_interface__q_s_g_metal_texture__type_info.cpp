//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgtexture_platform.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#if QT_CONFIG(metal) || defined(Q_QDOC)
#include <QtQuick/QtQuick>
#include <QtQuick/qsgtexture_platform.h>
#include <QtCore/qmetatype.h>

//  QNativeInterface::QSGMetalTexture::TypeInfo::TypeInfo()
extern "C" Q_DECL_EXPORT
QNativeInterface::QSGMetalTexture::TypeInfo *ritual_ZN16QNativeInterface15QSGMetalTexture8TypeInfoC1Ev() {
  return new QNativeInterface::QSGMetalTexture::TypeInfo();
}

//  QNativeInterface::QSGMetalTexture::TypeInfo::TypeInfo(const
//      QNativeInterface::QSGMetalTexture::TypeInfo &other)
extern "C" Q_DECL_EXPORT
QNativeInterface::QSGMetalTexture::TypeInfo *ritual_ZN16QNativeInterface15QSGMetalTexture8TypeInfoC1ERKS1_(
    const QNativeInterface::QSGMetalTexture::TypeInfo *other) {
  return new QNativeInterface::QSGMetalTexture::TypeInfo(*other);
}

//  QNativeInterface::QSGMetalTexture::TypeInfo::~TypeInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface15QSGMetalTexture8TypeInfoD1Ev(
    QNativeInterface::QSGMetalTexture::TypeInfo *self) {
  delete self;
}

//  the QMetaType of QNativeInterface::QSGMetalTexture::TypeInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeInterface_QSGMetalTexture_TypeInfo() {
  return new QMetaType(QMetaType::fromType<QNativeInterface::QSGMetalTexture::TypeInfo>());
}

#endif  // QT_CONFIG(metal) || defined(Q_QDOC)
