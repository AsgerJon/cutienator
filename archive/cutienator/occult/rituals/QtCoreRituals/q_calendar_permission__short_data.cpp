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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  QCalendarPermission::ShortData::~ShortData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCalendarPermission9ShortDataD1Ev(
    QCalendarPermission::ShortData *self) {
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

//  the QMetaType of QCalendarPermission::ShortData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCalendarPermission_ShortData() {
  return new QMetaType(QMetaType::fromType<QCalendarPermission::ShortData>());
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
