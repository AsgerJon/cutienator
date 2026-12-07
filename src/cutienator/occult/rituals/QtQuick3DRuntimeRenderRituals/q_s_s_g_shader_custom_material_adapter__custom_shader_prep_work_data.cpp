//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgshadermaterialadapter_
//  p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgshadermaterialadapter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData::~CustomShaderP
//      repWorkData()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QSSGShaderCustomMaterialAdapter24CustomShaderPrepWorkDataD1Ev(
    QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData::CustomShaderPr
//      epWorkData()
extern "C" Q_DECL_EXPORT
QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData *ritual_ZN31QSSGShaderCustomMaterialAdapter24CustomShaderPrepWorkDataC1Ev() {
  return new QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData();
}

//  QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData::CustomShaderPr
//      epWorkData(const
//      QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData &other)
extern "C" Q_DECL_EXPORT
QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData *ritual_ZN31QSSGShaderCustomMaterialAdapter24CustomShaderPrepWorkDataC1ERKS0_(
    const QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData *other) {
  return new QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData(
      *other);
}

//  reads the data member QByteArrayList
//      QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData::inputs
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_31QSSGShaderCustomMaterialAdapter24CustomShaderPrepWorkData6inputs(
    QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData *self) {
  return &self->inputs;
}

//  writes the data member QByteArrayList
//      QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData::inputs
extern "C" Q_DECL_EXPORT
void ritual_set_31QSSGShaderCustomMaterialAdapter24CustomShaderPrepWorkData6inputs(
    QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData *self,
    const QList<QByteArray> *value) {
  self->inputs = *value;
}

//  reads the data member QByteArrayList
//      QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData::outputs
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_31QSSGShaderCustomMaterialAdapter24CustomShaderPrepWorkData7outputs(
    QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData *self) {
  return &self->outputs;
}

//  writes the data member QByteArrayList
//      QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData::outputs
extern "C" Q_DECL_EXPORT
void ritual_set_31QSSGShaderCustomMaterialAdapter24CustomShaderPrepWorkData7outputs(
    QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData *self,
    const QList<QByteArray> *value) {
  self->outputs = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderCustomMaterialAdapter_CustomShaderPrepWorkData() {
  return new QMetaType(QMetaType::fromType<QSSGShaderCustomMaterialAdapter::CustomShaderPrepWorkData>());
}
