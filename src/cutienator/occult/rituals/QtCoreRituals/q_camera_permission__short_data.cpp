//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>

//  QCameraPermission::ShortData::ShortData()
extern "C" Q_DECL_EXPORT
QCameraPermission::ShortData *ritual_ZN17QCameraPermission9ShortDataC1Ev() {
  return new QCameraPermission::ShortData();
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  QCameraPermission::ShortData::~ShortData()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QCameraPermission9ShortDataD1Ev(
    QCameraPermission::ShortData *self) {
  delete self;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  the QMetaType of QCameraPermission::ShortData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCameraPermission_ShortData() {
  return new QMetaType(QMetaType::fromType<QCameraPermission::ShortData>());
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
