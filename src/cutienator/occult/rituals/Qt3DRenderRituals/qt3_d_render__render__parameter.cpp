//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/parameter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/parameter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/uniform_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>

//  Qt3DRender::Render::Parameter::Parameter()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Parameter *ritual_ZN10Qt3DRender6Render9ParameterC1Ev() {
  return new Qt3DRender::Render::Parameter();
}

//  void Qt3DRender::Render::Parameter::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render9Parameter7cleanupEv(
    Qt3DRender::Render::Parameter *self) {
  self->cleanup();
}

//  void Qt3DRender::Render::Parameter::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render9Parameter16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Parameter *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  QString Qt3DRender::Render::Parameter::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10Qt3DRender6Render9Parameter4nameEv(
    const Qt3DRender::Render::Parameter *self) {
  return new QString(self->name());
}

//  int Qt3DRender::Render::Parameter::nameId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render9Parameter6nameIdEv(
    const Qt3DRender::Render::Parameter *self) {
  return self->nameId();
}

//  const UniformValue &Qt3DRender::Render::Parameter::uniformValue() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UniformValue *ritual_ZNK10Qt3DRender6Render9Parameter12uniformValueEv(
    const Qt3DRender::Render::Parameter *self) {
  return new Qt3DRender::Render::UniformValue(self->uniformValue());
}

//  QVariant Qt3DRender::Render::Parameter::backendValue() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK10Qt3DRender6Render9Parameter12backendValueEv(
    const Qt3DRender::Render::Parameter *self) {
  return new QVariant(self->backendValue());
}

//  void Qt3DRender::Render::Parameter::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render9Parameter16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Parameter *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::Parameter::syncFromFrontEnd(frontEnd, firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString Qt3DRender::Render::Parameter::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender6Render9Parameter6m_name(
    Qt3DRender::Render::Parameter *self) {
  return new QString(self->m_name);
}

//  writes the data member QString Qt3DRender::Render::Parameter::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Parameter6m_name(
    Qt3DRender::Render::Parameter *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QVariant
//      Qt3DRender::Render::Parameter::m_backendValue
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_10Qt3DRender6Render9Parameter14m_backendValue(
    Qt3DRender::Render::Parameter *self) {
  return &self->m_backendValue;
}

//  writes the data member QVariant
//      Qt3DRender::Render::Parameter::m_backendValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Parameter14m_backendValue(
    Qt3DRender::Render::Parameter *self,
    const QVariant *value) {
  self->m_backendValue = *value;
}

//  reads the data member UniformValue
//      Qt3DRender::Render::Parameter::m_uniformValue
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UniformValue *ritual_get_10Qt3DRender6Render9Parameter14m_uniformValue(
    Qt3DRender::Render::Parameter *self) {
  return &self->m_uniformValue;
}

//  writes the data member UniformValue
//      Qt3DRender::Render::Parameter::m_uniformValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Parameter14m_uniformValue(
    Qt3DRender::Render::Parameter *self,
    const Qt3DRender::Render::UniformValue *value) {
  self->m_uniformValue = *value;
}

//  reads the data member int Qt3DRender::Render::Parameter::m_nameId
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render9Parameter8m_nameId(
    Qt3DRender::Render::Parameter *self) {
  return self->m_nameId;
}

//  writes the data member int Qt3DRender::Render::Parameter::m_nameId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Parameter8m_nameId(
    Qt3DRender::Render::Parameter *self,
    int value) {
  self->m_nameId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::Parameter, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_Parameter() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::Parameter>());
}
