//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSSGSceneDesc::Scene::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc5Scene5resetEv(QSSGSceneDesc::Scene *self) {
  self->reset();
}

//  void QSSGSceneDesc::Scene::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc5Scene7cleanupEv(QSSGSceneDesc::Scene *self) {
  self->cleanup();
}

//  QSSGSceneDesc::Scene::~Scene()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc5SceneD1Ev(QSSGSceneDesc::Scene *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#include <QtCore/qlist.h>

//  QSSGSceneDesc::Scene::Scene()
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Scene *ritual_ZN13QSSGSceneDesc5SceneC1Ev() {
  return new QSSGSceneDesc::Scene();
}

//  QSSGSceneDesc::Scene::Scene(const QSSGSceneDesc::Scene &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Scene *ritual_ZN13QSSGSceneDesc5SceneC1ERKS0_(
    const QSSGSceneDesc::Scene *other) {
  return new QSSGSceneDesc::Scene(*other);
}

//  reads the data member Node * QSSGSceneDesc::Scene::root
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Node *ritual_get_13QSSGSceneDesc5Scene4root(
    QSSGSceneDesc::Scene *self) {
  return self->root;
}

//  writes the data member Node * QSSGSceneDesc::Scene::root
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc5Scene4root(
    QSSGSceneDesc::Scene *self,
    QSSGSceneDesc::Node *value) {
  self->root = value;
}

//  reads the data member QString QSSGSceneDesc::Scene::id
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QSSGSceneDesc5Scene2id(QSSGSceneDesc::Scene *self) {
  return new QString(self->id);
}

//  writes the data member QString QSSGSceneDesc::Scene::id
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc5Scene2id(
    QSSGSceneDesc::Scene *self,
    const QString *value) {
  self->id = *value;
}

//  reads the data member MeshStorage QSSGSceneDesc::Scene::meshStorage
extern "C" Q_DECL_EXPORT
QList<QSSGMesh::Mesh> *ritual_get_13QSSGSceneDesc5Scene11meshStorage(
    QSSGSceneDesc::Scene *self) {
  return &self->meshStorage;
}

//  writes the data member MeshStorage QSSGSceneDesc::Scene::meshStorage
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc5Scene11meshStorage(
    QSSGSceneDesc::Scene *self,
    const QList<QSSGMesh::Mesh> *value) {
  self->meshStorage = *value;
}

//  reads the data member Animations QSSGSceneDesc::Scene::animations
extern "C" Q_DECL_EXPORT
QList<QSSGSceneDesc::Animation *> *ritual_get_13QSSGSceneDesc5Scene10animations(
    QSSGSceneDesc::Scene *self) {
  return &self->animations;
}

//  writes the data member Animations QSSGSceneDesc::Scene::animations
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc5Scene10animations(
    QSSGSceneDesc::Scene *self,
    const QList<QSSGSceneDesc::Animation *> *value) {
  self->animations = *value;
}

//  reads the data member QString QSSGSceneDesc::Scene::sourceDir
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QSSGSceneDesc5Scene9sourceDir(
    QSSGSceneDesc::Scene *self) {
  return new QString(self->sourceDir);
}

//  writes the data member QString QSSGSceneDesc::Scene::sourceDir
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc5Scene9sourceDir(
    QSSGSceneDesc::Scene *self,
    const QString *value) {
  self->sourceDir = *value;
}

//  reads the data member quint16 QSSGSceneDesc::Scene::nodeId
extern "C" Q_DECL_EXPORT
quint16 ritual_get_13QSSGSceneDesc5Scene6nodeId(QSSGSceneDesc::Scene *self) {
  return self->nodeId;
}

//  writes the data member quint16 QSSGSceneDesc::Scene::nodeId
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc5Scene6nodeId(
    QSSGSceneDesc::Scene *self,
    quint16 value) {
  self->nodeId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSceneDesc::Scene, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_Scene() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::Scene>());
}
