//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgtexture_platform.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#if QT_CONFIG(metal) || defined(Q_QDOC)
#include <QtQuick/QtQuick>
#include <QtQuick/qsgtexture_platform.h>

//  QNativeInterface::QSGMetalTexture::TypeInfo::TypeInfo()
extern "C" Q_DECL_EXPORT
QNativeInterface::QSGMetalTexture::TypeInfo *ritual_ZN16QNativeInterface15QSGMetalTexture8TypeInfoC1Ev() {
  return new QNativeInterface::QSGMetalTexture::TypeInfo();
}

#endif  // QT_CONFIG(metal) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(metal) || defined(Q_QDOC)

//  QNativeInterface::QSGMetalTexture::TypeInfo::~TypeInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface15QSGMetalTexture8TypeInfoD1Ev(
    QNativeInterface::QSGMetalTexture::TypeInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(metal) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(metal) || defined(Q_QDOC)

//  the QMetaType of QNativeInterface::QSGMetalTexture::TypeInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeInterface_QSGMetalTexture_TypeInfo() {
  return new QMetaType(QMetaType::fromType<QNativeInterface::QSGMetalTexture::TypeInfo>());
}

#endif  // QT_CONFIG(metal) || defined(Q_QDOC)
