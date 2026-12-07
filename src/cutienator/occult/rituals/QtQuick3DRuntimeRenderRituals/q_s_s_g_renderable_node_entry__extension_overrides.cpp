//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderableNodeEntry::ExtensionOverrides::~ExtensionOverrides()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSSGRenderableNodeEntry18ExtensionOverridesD1Ev(
    QSSGRenderableNodeEntry::ExtensionOverrides *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qmatrix4x4.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrendergraphobject.h>
#include <QtCore/qlist.h>

//  QSSGRenderableNodeEntry::ExtensionOverrides::ExtensionOverrides()
extern "C" Q_DECL_EXPORT
QSSGRenderableNodeEntry::ExtensionOverrides *ritual_ZN23QSSGRenderableNodeEntry18ExtensionOverridesC1Ev() {
  return new QSSGRenderableNodeEntry::ExtensionOverrides();
}

//  QSSGRenderableNodeEntry::ExtensionOverrides::ExtensionOverrides(const
//      QSSGRenderableNodeEntry::ExtensionOverrides &other)
extern "C" Q_DECL_EXPORT
QSSGRenderableNodeEntry::ExtensionOverrides *ritual_ZN23QSSGRenderableNodeEntry18ExtensionOverridesC1ERKS0_(
    const QSSGRenderableNodeEntry::ExtensionOverrides *other) {
  return new QSSGRenderableNodeEntry::ExtensionOverrides(*other);
}

//  reads the data member QMatrix4x4
//      QSSGRenderableNodeEntry::ExtensionOverrides::globalTransform
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_23QSSGRenderableNodeEntry18ExtensionOverrides15globalTransform(
    QSSGRenderableNodeEntry::ExtensionOverrides *self) {
  return &self->globalTransform;
}

//  writes the data member QMatrix4x4
//      QSSGRenderableNodeEntry::ExtensionOverrides::globalTransform
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGRenderableNodeEntry18ExtensionOverrides15globalTransform(
    QSSGRenderableNodeEntry::ExtensionOverrides *self,
    const QMatrix4x4 *value) {
  self->globalTransform = *value;
}

//  reads the data member QVector<QSSGRenderGraphObject *>
//      QSSGRenderableNodeEntry::ExtensionOverrides::materials
extern "C" Q_DECL_EXPORT
QList<QSSGRenderGraphObject *> *ritual_get_23QSSGRenderableNodeEntry18ExtensionOverrides9materials(
    QSSGRenderableNodeEntry::ExtensionOverrides *self) {
  return &self->materials;
}

//  writes the data member QVector<QSSGRenderGraphObject *>
//      QSSGRenderableNodeEntry::ExtensionOverrides::materials
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGRenderableNodeEntry18ExtensionOverrides9materials(
    QSSGRenderableNodeEntry::ExtensionOverrides *self,
    const QList<QSSGRenderGraphObject *> *value) {
  self->materials = *value;
}

//  reads the data member float
//      QSSGRenderableNodeEntry::ExtensionOverrides::globalOpacity
extern "C" Q_DECL_EXPORT
float ritual_get_23QSSGRenderableNodeEntry18ExtensionOverrides13globalOpacity(
    QSSGRenderableNodeEntry::ExtensionOverrides *self) {
  return self->globalOpacity;
}

//  writes the data member float
//      QSSGRenderableNodeEntry::ExtensionOverrides::globalOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGRenderableNodeEntry18ExtensionOverrides13globalOpacity(
    QSSGRenderableNodeEntry::ExtensionOverrides *self,
    float value) {
  self->globalOpacity = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderableNodeEntry::ExtensionOverrides, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderableNodeEntry_ExtensionOverrides() {
  return new QMetaType(QMetaType::fromType<QSSGRenderableNodeEntry::ExtensionOverrides>());
}
