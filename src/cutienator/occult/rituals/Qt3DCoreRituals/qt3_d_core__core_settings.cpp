//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/coresettings_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/coresettings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::CoreSettings::CoreSettings()
extern "C" Q_DECL_EXPORT
Qt3DCore::CoreSettings *ritual_ZN8Qt3DCore12CoreSettingsC1Ev() {
  return new Qt3DCore::CoreSettings();
}

//  void Qt3DCore::CoreSettings::setAspect(QCoreAspect *aspect)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12CoreSettings9setAspectEPNS_11QCoreAspectE(
    Qt3DCore::CoreSettings *self,
    Qt3DCore::QCoreAspect *aspect) {
  self->setAspect(aspect);
}

//  void Qt3DCore::CoreSettings::syncFromFrontEnd(const Qt3DCore::QNode
//      *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore12CoreSettings16syncFromFrontEndEPKNS_5QNodeEb(
    Qt3DCore::CoreSettings *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  void Qt3DCore::CoreSettings::syncFromFrontEnd(const Qt3DCore::QNode
//      *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore12CoreSettings16syncFromFrontEndEPKNS_5QNodeEb(
    Qt3DCore::CoreSettings *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DCore::CoreSettings::syncFromFrontEnd(frontEnd, firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QCoreAspect * Qt3DCore::CoreSettings::m_aspect
extern "C" Q_DECL_EXPORT
Qt3DCore::QCoreAspect *ritual_get_8Qt3DCore12CoreSettings8m_aspect(
    Qt3DCore::CoreSettings *self) {
  return self->m_aspect;
}

//  writes the data member QCoreAspect * Qt3DCore::CoreSettings::m_aspect
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore12CoreSettings8m_aspect(
    Qt3DCore::CoreSettings *self,
    Qt3DCore::QCoreAspect *value) {
  self->m_aspect = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::CoreSettings, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_CoreSettings() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::CoreSettings>());
}
