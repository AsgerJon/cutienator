//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>

//  void QLocationPermission::setAccuracy(Accuracy accuracy)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLocationPermission11setAccuracyENS_8AccuracyE(
    QLocationPermission *self,
    QLocationPermission::Accuracy accuracy) {
  self->setAccuracy(accuracy);
}

//  Accuracy QLocationPermission::accuracy() const
extern "C" Q_DECL_EXPORT
QLocationPermission::Accuracy ritual_ZNK19QLocationPermission8accuracyEv(
    const QLocationPermission *self) {
  return self->accuracy();
}

//  void QLocationPermission::setAvailability(Availability availability)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLocationPermission15setAvailabilityENS_12AvailabilityE(
    QLocationPermission *self,
    QLocationPermission::Availability availability) {
  self->setAvailability(availability);
}

//  Availability QLocationPermission::availability() const
extern "C" Q_DECL_EXPORT
QLocationPermission::Availability ritual_ZNK19QLocationPermission12availabilityEv(
    const QLocationPermission *self) {
  return self->availability();
}

//  QLocationPermission::QLocationPermission()
extern "C" Q_DECL_EXPORT
QLocationPermission *ritual_ZN19QLocationPermissionC1Ev() {
  return new QLocationPermission();
}

//  QLocationPermission::QLocationPermission(const QLocationPermission
//      &other)
extern "C" Q_DECL_EXPORT
QLocationPermission *ritual_ZN19QLocationPermissionC1ERKS_(
    const QLocationPermission *other) {
  return new QLocationPermission(*other);
}

//  QLocationPermission::QLocationPermission(QLocationPermission &&other)
extern "C" Q_DECL_EXPORT
QLocationPermission *ritual_ZN19QLocationPermissionC1EOS_(
    QLocationPermission *other) {
  return new QLocationPermission(std::move(*other));
}

//  QLocationPermission::~QLocationPermission()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLocationPermissionD1Ev(QLocationPermission *self) {
  delete self;
}

//  QLocationPermission &QLocationPermission::operator=(const
//      QLocationPermission &other)
extern "C" Q_DECL_EXPORT
QLocationPermission *ritual_ZN19QLocationPermissionaSERKS_(
    QLocationPermission *self,
    const QLocationPermission *other) {
  return &(self->operator=(*other));
}

//  QLocationPermission &QLocationPermission::operator=(QLocationPermission
//      &&other)
extern "C" Q_DECL_EXPORT
QLocationPermission *ritual_ZN19QLocationPermissionaSEOS_(
    QLocationPermission *self,
    QLocationPermission *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QLocationPermission::swap(QLocationPermission &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLocationPermission4swapERS_(
    QLocationPermission *self,
    QLocationPermission *other) {
  self->swap(*other);
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  the QMetaType of QLocationPermission, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLocationPermission() {
  return new QMetaType(QMetaType::fromType<QLocationPermission>());
}

//  the meta-object moc wrote for QLocationPermission, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QLocationPermission() {
  return &QLocationPermission::staticMetaObject;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
