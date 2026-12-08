//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>

//  QLocationPermission::ShortData::ShortData()
extern "C" Q_DECL_EXPORT
QLocationPermission::ShortData *ritual_ZN19QLocationPermission9ShortDataC1Ev() {
  return new QLocationPermission::ShortData();
}

//  reads the data member Accuracy QLocationPermission::ShortData::accuracy
extern "C" Q_DECL_EXPORT
QLocationPermission::Accuracy ritual_get_19QLocationPermission9ShortData8accuracy(
    QLocationPermission::ShortData *self) {
  return self->accuracy;
}

//  writes the data member Accuracy QLocationPermission::ShortData::accuracy
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocationPermission9ShortData8accuracy(
    QLocationPermission::ShortData *self,
    QLocationPermission::Accuracy value) {
  self->accuracy = value;
}

//  reads the data member Availability
//      QLocationPermission::ShortData::availability
extern "C" Q_DECL_EXPORT
QLocationPermission::Availability ritual_get_19QLocationPermission9ShortData12availability(
    QLocationPermission::ShortData *self) {
  return self->availability;
}

//  writes the data member Availability
//      QLocationPermission::ShortData::availability
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocationPermission9ShortData12availability(
    QLocationPermission::ShortData *self,
    QLocationPermission::Availability value) {
  self->availability = value;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  QLocationPermission::ShortData::~ShortData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLocationPermission9ShortDataD1Ev(
    QLocationPermission::ShortData *self) {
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

//  the QMetaType of QLocationPermission::ShortData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLocationPermission_ShortData() {
  return new QMetaType(QMetaType::fromType<QLocationPermission::ShortData>());
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
