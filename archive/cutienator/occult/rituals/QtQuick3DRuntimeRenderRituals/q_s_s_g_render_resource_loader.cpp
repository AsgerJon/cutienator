//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderresourceloader_p
//  .h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderresourceloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderResourceLoader::QSSGRenderResourceLoader()
extern "C" Q_DECL_EXPORT
QSSGRenderResourceLoader *ritual_ZN24QSSGRenderResourceLoaderC1Ev() {
  return new QSSGRenderResourceLoader();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/ssg/qssgrendergraphobject.h>
#include <QtQuick3DRuntimeRender/private/qssgrendererutil_p.h>
#include <QtCore/qlist.h>

//  reads the data member QVector<QSSGRenderGraphObject *>
//      QSSGRenderResourceLoader::geometries
extern "C" Q_DECL_EXPORT
QList<QSSGRenderGraphObject *> *ritual_get_24QSSGRenderResourceLoader10geometries(
    QSSGRenderResourceLoader *self) {
  return &self->geometries;
}

//  writes the data member QVector<QSSGRenderGraphObject *>
//      QSSGRenderResourceLoader::geometries
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderResourceLoader10geometries(
    QSSGRenderResourceLoader *self,
    const QList<QSSGRenderGraphObject *> *value) {
  self->geometries = *value;
}

//  reads the data member QVector<QSSGRenderGraphObject *>
//      QSSGRenderResourceLoader::textures
extern "C" Q_DECL_EXPORT
QList<QSSGRenderGraphObject *> *ritual_get_24QSSGRenderResourceLoader8textures(
    QSSGRenderResourceLoader *self) {
  return &self->textures;
}

//  writes the data member QVector<QSSGRenderGraphObject *>
//      QSSGRenderResourceLoader::textures
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderResourceLoader8textures(
    QSSGRenderResourceLoader *self,
    const QList<QSSGRenderGraphObject *> *value) {
  self->textures = *value;
}

//  reads the data member QVector<QSSGRenderPath>
//      QSSGRenderResourceLoader::meshes
extern "C" Q_DECL_EXPORT
QList<QSSGRenderPath> *ritual_get_24QSSGRenderResourceLoader6meshes(
    QSSGRenderResourceLoader *self) {
  return &self->meshes;
}

//  writes the data member QVector<QSSGRenderPath>
//      QSSGRenderResourceLoader::meshes
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderResourceLoader6meshes(
    QSSGRenderResourceLoader *self,
    const QList<QSSGRenderPath> *value) {
  self->meshes = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderResourceLoader, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderResourceLoader() {
  return new QMetaType(QMetaType::fromType<QSSGRenderResourceLoader>());
}
