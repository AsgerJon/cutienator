//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qinputsettings_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qinputsettings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QInputSettingsData::~QInputSettingsData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput18QInputSettingsDataD1Ev(
    Qt3DInput::QInputSettingsData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DInput::QInputSettingsData::QInputSettingsData()
extern "C" Q_DECL_EXPORT
Qt3DInput::QInputSettingsData *ritual_ZN9Qt3DInput18QInputSettingsDataC1Ev() {
  return new Qt3DInput::QInputSettingsData();
}

//  Qt3DInput::QInputSettingsData::QInputSettingsData(const
//      Qt3DInput::QInputSettingsData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QInputSettingsData *ritual_ZN9Qt3DInput18QInputSettingsDataC1ERKS0_(
    const Qt3DInput::QInputSettingsData *other) {
  return new Qt3DInput::QInputSettingsData(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qobject.h>

//  reads the data member QPointer<QObject>
//      Qt3DInput::QInputSettingsData::eventSource
extern "C" Q_DECL_EXPORT
QObject *ritual_get_9Qt3DInput18QInputSettingsData11eventSource(
    Qt3DInput::QInputSettingsData *self) {
  return (self->eventSource).data();
}

//  writes the data member QPointer<QObject>
//      Qt3DInput::QInputSettingsData::eventSource
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput18QInputSettingsData11eventSource(
    Qt3DInput::QInputSettingsData *self,
    QObject *value) {
  self->eventSource = QPointer<QObject>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QInputSettingsData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QInputSettingsData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QInputSettingsData>());
}
