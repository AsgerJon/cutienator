//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>

//  QContactsPermission::ShortData::ShortData()
extern "C" Q_DECL_EXPORT
QContactsPermission::ShortData *ritual_ZN19QContactsPermission9ShortDataC1Ev() {
  return new QContactsPermission::ShortData();
}

//  reads the data member AccessMode QContactsPermission::ShortData::mode
extern "C" Q_DECL_EXPORT
QContactsPermission::AccessMode ritual_get_19QContactsPermission9ShortData4mode(
    QContactsPermission::ShortData *self) {
  return self->mode;
}

//  writes the data member AccessMode QContactsPermission::ShortData::mode
extern "C" Q_DECL_EXPORT
void ritual_set_19QContactsPermission9ShortData4mode(
    QContactsPermission::ShortData *self,
    QContactsPermission::AccessMode value) {
  self->mode = value;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
