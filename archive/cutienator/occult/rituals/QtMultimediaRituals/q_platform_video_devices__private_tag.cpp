//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qplatformvideodevices_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformvideodevices_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPlatformVideoDevices::PrivateTag::PrivateTag()
extern "C" Q_DECL_EXPORT
QPlatformVideoDevices::PrivateTag *ritual_ZN21QPlatformVideoDevices10PrivateTagC1Ev() {
  return new QPlatformVideoDevices::PrivateTag();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QPlatformVideoDevices::PrivateTag::~PrivateTag()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPlatformVideoDevices10PrivateTagD1Ev(
    QPlatformVideoDevices::PrivateTag *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlatformVideoDevices::PrivateTag, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformVideoDevices_PrivateTag() {
  return new QMetaType(QMetaType::fromType<QPlatformVideoDevices::PrivateTag>());
}
