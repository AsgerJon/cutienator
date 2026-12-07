//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGLayerRenderData::ExtensionContext::ExtensionContext()
extern "C" Q_DECL_EXPORT
QSSGLayerRenderData::ExtensionContext *ritual_ZN19QSSGLayerRenderData16ExtensionContextC1Ev() {
  return new QSSGLayerRenderData::ExtensionContext();
}

//  QSSGLayerRenderData::ExtensionContext::ExtensionContext(const
//      QSSGRenderExtension &ownerExt, QSSGRenderCamera *cam, size_t idx,
//      quint32 slot)
extern "C" Q_DECL_EXPORT
QSSGLayerRenderData::ExtensionContext *ritual_ZN19QSSGLayerRenderData16ExtensionContextC1ERK19QSSGRenderExtensionP16QSSGRenderCameramj(
    const QSSGRenderExtension *ownerExt,
    QSSGRenderCamera *cam,
    size_t idx,
    quint32 slot) {
  return new QSSGLayerRenderData::ExtensionContext(
      *ownerExt,
      cam,
      idx,
      slot);
}

//  reads the data member const QSSGRenderExtension *
//      QSSGLayerRenderData::ExtensionContext::owner
extern "C" Q_DECL_EXPORT
const QSSGRenderExtension *ritual_get_19QSSGLayerRenderData16ExtensionContext5owner(
    QSSGLayerRenderData::ExtensionContext *self) {
  return self->owner;
}

//  writes the data member const QSSGRenderExtension *
//      QSSGLayerRenderData::ExtensionContext::owner
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGLayerRenderData16ExtensionContext5owner(
    QSSGLayerRenderData::ExtensionContext *self,
    const QSSGRenderExtension *value) {
  self->owner = value;
}

//  reads the data member QSSGRenderCamera *
//      QSSGLayerRenderData::ExtensionContext::camera
extern "C" Q_DECL_EXPORT
QSSGRenderCamera *ritual_get_19QSSGLayerRenderData16ExtensionContext6camera(
    QSSGLayerRenderData::ExtensionContext *self) {
  return self->camera;
}

//  writes the data member QSSGRenderCamera *
//      QSSGLayerRenderData::ExtensionContext::camera
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGLayerRenderData16ExtensionContext6camera(
    QSSGLayerRenderData::ExtensionContext *self,
    QSSGRenderCamera *value) {
  self->camera = value;
}

//  reads the data member QSSGRenderablesFilters
//      QSSGLayerRenderData::ExtensionContext::filter
extern "C" Q_DECL_EXPORT
int ritual_get_19QSSGLayerRenderData16ExtensionContext6filter(
    QSSGLayerRenderData::ExtensionContext *self) {
  return static_cast<int>(self->filter.toInt());
}

//  writes the data member QSSGRenderablesFilters
//      QSSGLayerRenderData::ExtensionContext::filter
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGLayerRenderData16ExtensionContext6filter(
    QSSGLayerRenderData::ExtensionContext *self,
    int value) {
  self->filter = QFlags<QSSGRenderablesFilter>::fromInt(value);
}

//  reads the data member size_t QSSGLayerRenderData::ExtensionContext::index
extern "C" Q_DECL_EXPORT
size_t ritual_get_19QSSGLayerRenderData16ExtensionContext5index(
    QSSGLayerRenderData::ExtensionContext *self) {
  return self->index;
}

//  writes the data member size_t
//      QSSGLayerRenderData::ExtensionContext::index
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGLayerRenderData16ExtensionContext5index(
    QSSGLayerRenderData::ExtensionContext *self,
    size_t value) {
  self->index = value;
}

//  reads the data member quint32 QSSGLayerRenderData::ExtensionContext::slot
extern "C" Q_DECL_EXPORT
quint32 ritual_get_19QSSGLayerRenderData16ExtensionContext4slot(
    QSSGLayerRenderData::ExtensionContext *self) {
  return self->slot;
}

//  writes the data member quint32
//      QSSGLayerRenderData::ExtensionContext::slot
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGLayerRenderData16ExtensionContext4slot(
    QSSGLayerRenderData::ExtensionContext *self,
    quint32 value) {
  self->slot = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSSGLayerRenderData::ExtensionContext::~ExtensionContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGLayerRenderData16ExtensionContextD1Ev(
    QSSGLayerRenderData::ExtensionContext *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLayerRenderData::ExtensionContext, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLayerRenderData_ExtensionContext() {
  return new QMetaType(QMetaType::fromType<QSSGLayerRenderData::ExtensionContext>());
}
