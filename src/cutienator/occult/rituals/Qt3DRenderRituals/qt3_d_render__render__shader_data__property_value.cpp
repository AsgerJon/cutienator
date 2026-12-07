//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/shaderdata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/shaderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::ShaderData::PropertyValue::~PropertyValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render10ShaderData13PropertyValueD1Ev(
    Qt3DRender::Render::ShaderData::PropertyValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>

//  Qt3DRender::Render::ShaderData::PropertyValue::PropertyValue()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderData::PropertyValue *ritual_ZN10Qt3DRender6Render10ShaderData13PropertyValueC1Ev() {
  return new Qt3DRender::Render::ShaderData::PropertyValue();
}

//  Qt3DRender::Render::ShaderData::PropertyValue::PropertyValue(const
//      Qt3DRender::Render::ShaderData::PropertyValue &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderData::PropertyValue *ritual_ZN10Qt3DRender6Render10ShaderData13PropertyValueC1ERKS2_(
    const Qt3DRender::Render::ShaderData::PropertyValue *other) {
  return new Qt3DRender::Render::ShaderData::PropertyValue(*other);
}

//  reads the data member QVariant
//      Qt3DRender::Render::ShaderData::PropertyValue::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_10Qt3DRender6Render10ShaderData13PropertyValue5value(
    Qt3DRender::Render::ShaderData::PropertyValue *self) {
  return &self->value;
}

//  writes the data member QVariant
//      Qt3DRender::Render::ShaderData::PropertyValue::value
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10ShaderData13PropertyValue5value(
    Qt3DRender::Render::ShaderData::PropertyValue *self,
    const QVariant *value) {
  self->value = *value;
}

//  reads the data member bool
//      Qt3DRender::Render::ShaderData::PropertyValue::isNode
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render10ShaderData13PropertyValue6isNode(
    Qt3DRender::Render::ShaderData::PropertyValue *self) {
  return self->isNode;
}

//  writes the data member bool
//      Qt3DRender::Render::ShaderData::PropertyValue::isNode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10ShaderData13PropertyValue6isNode(
    Qt3DRender::Render::ShaderData::PropertyValue *self,
    bool value) {
  self->isNode = value;
}

//  reads the data member bool
//      Qt3DRender::Render::ShaderData::PropertyValue::isArray
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render10ShaderData13PropertyValue7isArray(
    Qt3DRender::Render::ShaderData::PropertyValue *self) {
  return self->isArray;
}

//  writes the data member bool
//      Qt3DRender::Render::ShaderData::PropertyValue::isArray
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10ShaderData13PropertyValue7isArray(
    Qt3DRender::Render::ShaderData::PropertyValue *self,
    bool value) {
  self->isArray = value;
}

//  reads the data member bool
//      Qt3DRender::Render::ShaderData::PropertyValue::isTransformed
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render10ShaderData13PropertyValue13isTransformed(
    Qt3DRender::Render::ShaderData::PropertyValue *self) {
  return self->isTransformed;
}

//  writes the data member bool
//      Qt3DRender::Render::ShaderData::PropertyValue::isTransformed
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10ShaderData13PropertyValue13isTransformed(
    Qt3DRender::Render::ShaderData::PropertyValue *self,
    bool value) {
  self->isTransformed = value;
}

//  reads the data member QString
//      Qt3DRender::Render::ShaderData::PropertyValue::transformedPropertyNam
//      e
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender6Render10ShaderData13PropertyValue23transformedPropertyName(
    Qt3DRender::Render::ShaderData::PropertyValue *self) {
  return new QString(self->transformedPropertyName);
}

//  writes the data member QString
//      Qt3DRender::Render::ShaderData::PropertyValue::transformedPropertyNam
//      e
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10ShaderData13PropertyValue23transformedPropertyName(
    Qt3DRender::Render::ShaderData::PropertyValue *self,
    const QString *value) {
  self->transformedPropertyName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::ShaderData::PropertyValue, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_ShaderData_PropertyValue() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::ShaderData::PropertyValue>());
}
