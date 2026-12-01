//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>

//  QCalendarPermission::ShortData::ShortData()
extern "C" Q_DECL_EXPORT
QCalendarPermission::ShortData *ritual_ZN19QCalendarPermission9ShortDataC1Ev() {
  return new QCalendarPermission::ShortData();
}

//  reads the data member AccessMode QCalendarPermission::ShortData::mode
extern "C" Q_DECL_EXPORT
QCalendarPermission::AccessMode ritual_get_19QCalendarPermission9ShortData4mode(
    QCalendarPermission::ShortData *self) {
  return self->mode;
}

//  writes the data member AccessMode QCalendarPermission::ShortData::mode
extern "C" Q_DECL_EXPORT
void ritual_set_19QCalendarPermission9ShortData4mode(
    QCalendarPermission::ShortData *self,
    QCalendarPermission::AccessMode value) {
  self->mode = value;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
