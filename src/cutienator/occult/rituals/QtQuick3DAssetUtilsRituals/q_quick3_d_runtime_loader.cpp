//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DAsset
//  Utils/6.12.0/QtQuick3DAssetUtils/private/qquick3druntimeloader_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qquick3druntimeloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#if QT_CONFIG(mimetype)
#include <QtCore/qmimetype.h>
#endif
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/6.12.0/QtQuick3D/private/qquick3dmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/qquick3dobject.h>
#include <QtCore/qlist.h>

//  Only a class built on QQuick3DRuntimeLoader may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuick3DRuntimeLoader : QQuick3DRuntimeLoader {
  using QQuick3DRuntimeLoader::updateSpatialNode;
};

//  const QMetaObject *QQuick3DRuntimeLoader::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QQuick3DRuntimeLoader10metaObjectEv(
    const QQuick3DRuntimeLoader *self) {
  return self->metaObject();
}

//  void *QQuick3DRuntimeLoader::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QQuick3DRuntimeLoader11qt_metacastEPKc(
    QQuick3DRuntimeLoader *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DRuntimeLoader::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QQuick3DRuntimeLoader11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DRuntimeLoader *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DRuntimeLoader::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QQuick3DRuntimeLoader2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DRuntimeLoader::tr(s, c, n));
}

//  QQuick3DRuntimeLoader::QQuick3DRuntimeLoader(QQuick3DNode *parent)
extern "C" Q_DECL_EXPORT
QQuick3DRuntimeLoader *ritual_ZN21QQuick3DRuntimeLoaderC1EP12QQuick3DNode(
    QQuick3DNode *parent) {
  return new QQuick3DRuntimeLoader(parent);
}

//  QUrl QQuick3DRuntimeLoader::source() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK21QQuick3DRuntimeLoader6sourceEv(
    const QQuick3DRuntimeLoader *self) {
  return new QUrl(self->source());
}

//  void QQuick3DRuntimeLoader::setSource(const QUrl &newSource)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DRuntimeLoader9setSourceERK4QUrl(
    QQuick3DRuntimeLoader *self,
    const QUrl *newSource) {
  self->setSource(*newSource);
}

//  void QQuick3DRuntimeLoader::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DRuntimeLoader17componentCompleteEv(
    QQuick3DRuntimeLoader *self) {
  self->componentComplete();
}

//  QStringList QQuick3DRuntimeLoader::supportedExtensions()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN21QQuick3DRuntimeLoader19supportedExtensionsEv() {
  return new QList<QString>(QQuick3DRuntimeLoader::supportedExtensions());
}

#if QT_CONFIG(mimetype)
//  QList<QMimeType> QQuick3DRuntimeLoader::supportedMimeTypes()
extern "C" Q_DECL_EXPORT
QList<QMimeType> *ritual_ZN21QQuick3DRuntimeLoader18supportedMimeTypesEv() {
  return new QList<QMimeType>(QQuick3DRuntimeLoader::supportedMimeTypes());
}
#endif  // QT_CONFIG(mimetype)

//  Status QQuick3DRuntimeLoader::status() const
extern "C" Q_DECL_EXPORT
QQuick3DRuntimeLoader::Status ritual_ZNK21QQuick3DRuntimeLoader6statusEv(
    const QQuick3DRuntimeLoader *self) {
  return self->status();
}

//  QString QQuick3DRuntimeLoader::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QQuick3DRuntimeLoader11errorStringEv(
    const QQuick3DRuntimeLoader *self) {
  return new QString(self->errorString());
}

//  const QQuick3DBounds3 &QQuick3DRuntimeLoader::bounds() const
extern "C" Q_DECL_EXPORT
QQuick3DBounds3 *ritual_ZNK21QQuick3DRuntimeLoader6boundsEv(
    const QQuick3DRuntimeLoader *self) {
  return new QQuick3DBounds3(self->bounds());
}

//  QQuick3DInstancing *QQuick3DRuntimeLoader::instancing() const
extern "C" Q_DECL_EXPORT
QQuick3DInstancing *ritual_ZNK21QQuick3DRuntimeLoader10instancingEv(
    const QQuick3DRuntimeLoader *self) {
  return self->instancing();
}

//  void QQuick3DRuntimeLoader::setInstancing(QQuick3DInstancing
//      *newInstancing)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DRuntimeLoader13setInstancingEP18QQuick3DInstancing(
    QQuick3DRuntimeLoader *self,
    QQuick3DInstancing *newInstancing) {
  self->setInstancing(newInstancing);
}

//  QQuick3DObject *QQuick3DRuntimeLoader::query(const QString &name) const
extern "C" Q_DECL_EXPORT
QQuick3DObject *ritual_ZNK21QQuick3DRuntimeLoader5queryERK7QString(
    const QQuick3DRuntimeLoader *self,
    const QString *name) {
  return self->query(*name);
}

//  QList<QQuick3DObject *> QQuick3DRuntimeLoader::queryAll(QueryFilter
//      filter) const
extern "C" Q_DECL_EXPORT
QList<QQuick3DObject *> *ritual_ZNK21QQuick3DRuntimeLoader8queryAllENS_11QueryFilterE(
    const QQuick3DRuntimeLoader *self,
    QQuick3DRuntimeLoader::QueryFilter filter) {
  return new QList<QQuick3DObject *>(self->queryAll(filter));
}

//  void QQuick3DRuntimeLoader::sourceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DRuntimeLoader13sourceChangedEv(
    QQuick3DRuntimeLoader *self) {
  self->sourceChanged();
}

//  void QQuick3DRuntimeLoader::statusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DRuntimeLoader13statusChangedEv(
    QQuick3DRuntimeLoader *self) {
  self->statusChanged();
}

//  void QQuick3DRuntimeLoader::errorStringChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DRuntimeLoader18errorStringChangedEv(
    QQuick3DRuntimeLoader *self) {
  self->errorStringChanged();
}

//  void QQuick3DRuntimeLoader::boundsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DRuntimeLoader13boundsChangedEv(
    QQuick3DRuntimeLoader *self) {
  self->boundsChanged();
}

//  void QQuick3DRuntimeLoader::instancingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DRuntimeLoader17instancingChangedEv(
    QQuick3DRuntimeLoader *self) {
  self->instancingChanged();
}

//  QSSGRenderGraphObject
//      *QQuick3DRuntimeLoader::updateSpatialNode(QSSGRenderGraphObject
//      *node)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_ZN21QQuick3DRuntimeLoader17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DRuntimeLoader *self,
    QSSGRenderGraphObject *node) {
  return self->updateSpatialNode(node);
}

//  void QQuick3DRuntimeLoader::calculateBounds()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DRuntimeLoader15calculateBoundsEv(
    QQuick3DRuntimeLoader *self) {
  self->calculateBounds();
}

//  void QQuick3DRuntimeLoader::loadSource()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DRuntimeLoader10loadSourceEv(
    QQuick3DRuntimeLoader *self) {
  self->loadSource();
}

//  void QQuick3DRuntimeLoader::updateModels()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DRuntimeLoader12updateModelsEv(
    QQuick3DRuntimeLoader *self) {
  self->updateModels();
}

//  void QQuick3DRuntimeLoader::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QQuick3DRuntimeLoader17componentCompleteEv(
    QQuick3DRuntimeLoader *self) {
  self->QQuick3DRuntimeLoader::componentComplete();
}

//  QSSGRenderGraphObject
//      *QQuick3DRuntimeLoader::updateSpatialNode(QSSGRenderGraphObject
//      *node)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_own_ZN21QQuick3DRuntimeLoader17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DRuntimeLoader *self,
    QSSGRenderGraphObject *node) {
  return static_cast<OwnQQuick3DRuntimeLoader *>(self)->OwnQQuick3DRuntimeLoader::updateSpatialNode(
      node);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QQuick3DRuntimeLoader::m_assetId
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QQuick3DRuntimeLoader9m_assetId(
    QQuick3DRuntimeLoader *self) {
  return new QString(self->m_assetId);
}

//  writes the data member QString QQuick3DRuntimeLoader::m_assetId
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DRuntimeLoader9m_assetId(
    QQuick3DRuntimeLoader *self,
    const QString *value) {
  self->m_assetId = *value;
}

//  reads the data member QUrl QQuick3DRuntimeLoader::m_source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_21QQuick3DRuntimeLoader8m_source(
    QQuick3DRuntimeLoader *self) {
  return &self->m_source;
}

//  writes the data member QUrl QQuick3DRuntimeLoader::m_source
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DRuntimeLoader8m_source(
    QQuick3DRuntimeLoader *self,
    const QUrl *value) {
  self->m_source = *value;
}

//  reads the data member Status QQuick3DRuntimeLoader::m_status
extern "C" Q_DECL_EXPORT
QQuick3DRuntimeLoader::Status ritual_get_21QQuick3DRuntimeLoader8m_status(
    QQuick3DRuntimeLoader *self) {
  return self->m_status;
}

//  writes the data member Status QQuick3DRuntimeLoader::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DRuntimeLoader8m_status(
    QQuick3DRuntimeLoader *self,
    QQuick3DRuntimeLoader::Status value) {
  self->m_status = value;
}

//  reads the data member QString QQuick3DRuntimeLoader::m_errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QQuick3DRuntimeLoader13m_errorString(
    QQuick3DRuntimeLoader *self) {
  return new QString(self->m_errorString);
}

//  writes the data member QString QQuick3DRuntimeLoader::m_errorString
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DRuntimeLoader13m_errorString(
    QQuick3DRuntimeLoader *self,
    const QString *value) {
  self->m_errorString = *value;
}

//  reads the data member bool QQuick3DRuntimeLoader::m_boundsDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DRuntimeLoader13m_boundsDirty(
    QQuick3DRuntimeLoader *self) {
  return self->m_boundsDirty;
}

//  writes the data member bool QQuick3DRuntimeLoader::m_boundsDirty
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DRuntimeLoader13m_boundsDirty(
    QQuick3DRuntimeLoader *self,
    bool value) {
  self->m_boundsDirty = value;
}

//  reads the data member QQuick3DBounds3 QQuick3DRuntimeLoader::m_bounds
extern "C" Q_DECL_EXPORT
QQuick3DBounds3 *ritual_get_21QQuick3DRuntimeLoader8m_bounds(
    QQuick3DRuntimeLoader *self) {
  return &self->m_bounds;
}

//  writes the data member QQuick3DBounds3 QQuick3DRuntimeLoader::m_bounds
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DRuntimeLoader8m_bounds(
    QQuick3DRuntimeLoader *self,
    const QQuick3DBounds3 *value) {
  self->m_bounds = *value;
}

//  reads the data member QQuick3DInstancing *
//      QQuick3DRuntimeLoader::m_instancing
extern "C" Q_DECL_EXPORT
QQuick3DInstancing *ritual_get_21QQuick3DRuntimeLoader12m_instancing(
    QQuick3DRuntimeLoader *self) {
  return self->m_instancing;
}

//  writes the data member QQuick3DInstancing *
//      QQuick3DRuntimeLoader::m_instancing
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DRuntimeLoader12m_instancing(
    QQuick3DRuntimeLoader *self,
    QQuick3DInstancing *value) {
  self->m_instancing = value;
}

//  reads the data member bool QQuick3DRuntimeLoader::m_instancingChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DRuntimeLoader19m_instancingChanged(
    QQuick3DRuntimeLoader *self) {
  return self->m_instancingChanged;
}

//  writes the data member bool QQuick3DRuntimeLoader::m_instancingChanged
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DRuntimeLoader19m_instancingChanged(
    QQuick3DRuntimeLoader *self,
    bool value) {
  self->m_instancingChanged = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3D/6.12.0/QtQuick3D/private/qquick3dnode_p.h>

//  reads the data member QPointer<QQuick3DNode>
//      QQuick3DRuntimeLoader::m_root
extern "C" Q_DECL_EXPORT
QQuick3DNode *ritual_get_21QQuick3DRuntimeLoader6m_root(
    QQuick3DRuntimeLoader *self) {
  return (self->m_root).data();
}

//  writes the data member QPointer<QQuick3DNode>
//      QQuick3DRuntimeLoader::m_root
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DRuntimeLoader6m_root(
    QQuick3DRuntimeLoader *self,
    QQuick3DNode *value) {
  self->m_root = QPointer<QQuick3DNode>(value);
}

//  reads the data member QPointer<QQuick3DNode>
//      QQuick3DRuntimeLoader::m_imported
extern "C" Q_DECL_EXPORT
QQuick3DNode *ritual_get_21QQuick3DRuntimeLoader10m_imported(
    QQuick3DRuntimeLoader *self) {
  return (self->m_imported).data();
}

//  writes the data member QPointer<QQuick3DNode>
//      QQuick3DRuntimeLoader::m_imported
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DRuntimeLoader10m_imported(
    QQuick3DRuntimeLoader *self,
    QQuick3DNode *value) {
  self->m_imported = QPointer<QQuick3DNode>(value);
}
