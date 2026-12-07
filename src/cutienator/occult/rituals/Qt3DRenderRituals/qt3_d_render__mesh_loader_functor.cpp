//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qmesh_p.h, Qt 6.12.0. Edited by
//  hand on 2026-11-30: the constructor, with the code its table of
//  virtual functions needs, is added at the end. Kept as it is when the
//  generator runs again.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qurl.h>
#include <Qt3DCore/qnodeid.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/qmesh.h>
#include <Qt3DRender/private/qmesh_p.h>
#include <QtCore/private/qfactoryloader_p.h>
#include <QtCore/QDebug>
#include <QtCore/QFile>
#include <QtCore/QFileInfo>
#include <QtCore/QScopedPointer>
#if QT_CONFIG(mimetype)
#include <QtCore/QMimeDatabase>
#include <QtCore/QMimeType>
#endif
#include <QtCore/QBuffer>
#include <Qt3DRender/QRenderAspect>
#include <Qt3DCore/QAspectEngine>
#include <Qt3DCore/private/qscene_p.h>
#include <Qt3DCore/private/qdownloadhelperservice_p.h>
#include <Qt3DCore/private/qurlhelper_p.h>
#include <Qt3DRender/private/qrenderaspect_p.h>
#include <Qt3DRender/private/nodemanagers_p.h>
#include <Qt3DRender/private/qgeometryloaderinterface_p.h>
#include <Qt3DRender/private/renderlogging_p.h>
#include <Qt3DRender/private/qgeometryloaderfactory_p.h>
#include <Qt3DRender/private/geometryrenderermanager_p.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/geometry/qmesh.cpp, line 359, as _ZNK10Qt3DRender17MeshLoaderFunctor6equalsERKN8Qt3DCore16QGeometryFactoryE
namespace Qt3DRender {
using namespace Qt3DCore;
inline bool MeshLoaderFunctor::equals(const QGeometryFactory &other) const
{
    const MeshLoaderFunctor *otherFunctor = functor_cast<MeshLoaderFunctor>(&other);
    if (otherFunctor != nullptr)
        return (otherFunctor->m_sourcePath == m_sourcePath &&
                otherFunctor->m_sourceData.isEmpty() == m_sourceData.isEmpty() &&
                otherFunctor->m_meshName == m_meshName &&
                otherFunctor->m_downloaderService == m_downloaderService &&
                otherFunctor->m_nodeManagers == m_nodeManagers);
    return false;
}
}  // namespace Qt3DRender
//  -----------------------------------------------------------------------

//  void Qt3DRender::MeshLoaderFunctor::setNodeManagers(Render::NodeManagers
//      *managers)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17MeshLoaderFunctor15setNodeManagersEPNS_6Render12NodeManagersE(
    Qt3DRender::MeshLoaderFunctor *self,
    Qt3DRender::Render::NodeManagers *managers) {
  self->setNodeManagers(managers);
}

//  Render::NodeManagers *Qt3DRender::MeshLoaderFunctor::nodeManagers() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_ZNK10Qt3DRender17MeshLoaderFunctor12nodeManagersEv(
    const Qt3DRender::MeshLoaderFunctor *self) {
  return self->nodeManagers();
}

//  void Qt3DRender::MeshLoaderFunctor::setDownloaderService(Qt3DCore::QDownl
//      oadHelperService *service)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17MeshLoaderFunctor20setDownloaderServiceEPN8Qt3DCore22QDownloadHelperServiceE(
    Qt3DRender::MeshLoaderFunctor *self,
    Qt3DCore::QDownloadHelperService *service) {
  self->setDownloaderService(service);
}

//  Qt3DCore::QDownloadHelperService
//      *Qt3DRender::MeshLoaderFunctor::downloaderService() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QDownloadHelperService *ritual_ZNK10Qt3DRender17MeshLoaderFunctor17downloaderServiceEv(
    const Qt3DRender::MeshLoaderFunctor *self) {
  return self->downloaderService();
}

//  void Qt3DRender::MeshLoaderFunctor::setSourceData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17MeshLoaderFunctor13setSourceDataERK10QByteArray(
    Qt3DRender::MeshLoaderFunctor *self,
    const QByteArray *data) {
  self->setSourceData(*data);
}

//  QByteArray Qt3DRender::MeshLoaderFunctor::sourceData() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10Qt3DRender17MeshLoaderFunctor10sourceDataEv(
    const Qt3DRender::MeshLoaderFunctor *self) {
  return new QByteArray(self->sourceData());
}

//  QUrl Qt3DRender::MeshLoaderFunctor::sourcePath() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK10Qt3DRender17MeshLoaderFunctor10sourcePathEv(
    const Qt3DRender::MeshLoaderFunctor *self) {
  return new QUrl(self->sourcePath());
}

//  Qt3DCore::QNodeId Qt3DRender::MeshLoaderFunctor::mesh() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender17MeshLoaderFunctor4meshEv(
    const Qt3DRender::MeshLoaderFunctor *self) {
  return new Qt3DCore::QNodeId(self->mesh());
}

//  QString Qt3DRender::MeshLoaderFunctor::meshName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10Qt3DRender17MeshLoaderFunctor8meshNameEv(
    const Qt3DRender::MeshLoaderFunctor *self) {
  return new QString(self->meshName());
}

//  QMesh::Status Qt3DRender::MeshLoaderFunctor::status() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QMesh::Status ritual_ZNK10Qt3DRender17MeshLoaderFunctor6statusEv(
    const Qt3DRender::MeshLoaderFunctor *self) {
  return self->status();
}

//  Qt3DCore::QGeometry *Qt3DRender::MeshLoaderFunctor::operator()()
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometry *ritual_ZN10Qt3DRender17MeshLoaderFunctorclEv(
    Qt3DRender::MeshLoaderFunctor *self) {
  return self->operator()();
}

//  bool Qt3DRender::MeshLoaderFunctor::equals(const
//      Qt3DCore::QGeometryFactory &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender17MeshLoaderFunctor6equalsERKN8Qt3DCore16QGeometryFactoryE(
    const Qt3DRender::MeshLoaderFunctor *self,
    const Qt3DCore::QGeometryFactory *other) {
  return self->equals(*other);
}

//  qintptr Qt3DRender::MeshLoaderFunctor::id() const
extern "C" Q_DECL_EXPORT
qintptr ritual_ZNK10Qt3DRender17MeshLoaderFunctor2idEv(
    const Qt3DRender::MeshLoaderFunctor *self) {
  return self->id();
}

//  qintptr Qt3DRender::MeshLoaderFunctor::id() const
extern "C" Q_DECL_EXPORT
qintptr ritual_own_ZNK10Qt3DRender17MeshLoaderFunctor2idEv(
    const Qt3DRender::MeshLoaderFunctor *self) {
  return self->Qt3DRender::MeshLoaderFunctor::id();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::MeshLoaderFunctor::m_mesh
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender17MeshLoaderFunctor6m_mesh(
    Qt3DRender::MeshLoaderFunctor *self) {
  return &self->m_mesh;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::MeshLoaderFunctor::m_mesh
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17MeshLoaderFunctor6m_mesh(
    Qt3DRender::MeshLoaderFunctor *self,
    const Qt3DCore::QNodeId *value) {
  self->m_mesh = *value;
}

//  reads the data member QUrl Qt3DRender::MeshLoaderFunctor::m_sourcePath
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_10Qt3DRender17MeshLoaderFunctor12m_sourcePath(
    Qt3DRender::MeshLoaderFunctor *self) {
  return &self->m_sourcePath;
}

//  writes the data member QUrl Qt3DRender::MeshLoaderFunctor::m_sourcePath
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17MeshLoaderFunctor12m_sourcePath(
    Qt3DRender::MeshLoaderFunctor *self,
    const QUrl *value) {
  self->m_sourcePath = *value;
}

//  reads the data member QString Qt3DRender::MeshLoaderFunctor::m_meshName
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender17MeshLoaderFunctor10m_meshName(
    Qt3DRender::MeshLoaderFunctor *self) {
  return new QString(self->m_meshName);
}

//  writes the data member QString Qt3DRender::MeshLoaderFunctor::m_meshName
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17MeshLoaderFunctor10m_meshName(
    Qt3DRender::MeshLoaderFunctor *self,
    const QString *value) {
  self->m_meshName = *value;
}

//  reads the data member QByteArray
//      Qt3DRender::MeshLoaderFunctor::m_sourceData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender17MeshLoaderFunctor12m_sourceData(
    Qt3DRender::MeshLoaderFunctor *self) {
  return &self->m_sourceData;
}

//  writes the data member QByteArray
//      Qt3DRender::MeshLoaderFunctor::m_sourceData
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17MeshLoaderFunctor12m_sourceData(
    Qt3DRender::MeshLoaderFunctor *self,
    const QByteArray *value) {
  self->m_sourceData = *value;
}

//  reads the data member Render::NodeManagers *
//      Qt3DRender::MeshLoaderFunctor::m_nodeManagers
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_get_10Qt3DRender17MeshLoaderFunctor14m_nodeManagers(
    Qt3DRender::MeshLoaderFunctor *self) {
  return self->m_nodeManagers;
}

//  writes the data member Render::NodeManagers *
//      Qt3DRender::MeshLoaderFunctor::m_nodeManagers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17MeshLoaderFunctor14m_nodeManagers(
    Qt3DRender::MeshLoaderFunctor *self,
    Qt3DRender::Render::NodeManagers *value) {
  self->m_nodeManagers = value;
}

//  reads the data member Qt3DCore::QDownloadHelperService *
//      Qt3DRender::MeshLoaderFunctor::m_downloaderService
extern "C" Q_DECL_EXPORT
Qt3DCore::QDownloadHelperService *ritual_get_10Qt3DRender17MeshLoaderFunctor19m_downloaderService(
    Qt3DRender::MeshLoaderFunctor *self) {
  return self->m_downloaderService;
}

//  writes the data member Qt3DCore::QDownloadHelperService *
//      Qt3DRender::MeshLoaderFunctor::m_downloaderService
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17MeshLoaderFunctor19m_downloaderService(
    Qt3DRender::MeshLoaderFunctor *self,
    Qt3DCore::QDownloadHelperService *value) {
  self->m_downloaderService = value;
}

//  reads the data member QMesh::Status
//      Qt3DRender::MeshLoaderFunctor::m_status
extern "C" Q_DECL_EXPORT
Qt3DRender::QMesh::Status ritual_get_10Qt3DRender17MeshLoaderFunctor8m_status(
    Qt3DRender::MeshLoaderFunctor *self) {
  return self->m_status;
}

//  writes the data member QMesh::Status
//      Qt3DRender::MeshLoaderFunctor::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17MeshLoaderFunctor8m_status(
    Qt3DRender::MeshLoaderFunctor *self,
    Qt3DRender::QMesh::Status value) {
  self->m_status = value;
}

//  Added by hand on 2026-11-30: the constructor, and what the table of
//  virtual functions of Qt3DRender::MeshLoaderFunctor names that this
//  file did not have, with MeshDownloadRequest, which its call operator
//  makes, taken from qmesh.cpp. A release Qt exports neither class
//  ('Q_AUTOTEST_EXPORT'), so their tables are written here, from these
//  copies made 'inline'. 'geometryLoader' is a loader of plugins of
//  this file's own, beside Qt's: it finds the same plugins.

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it. Taken by hand.

//  from ../qt3d/src/render/renderlogging.cpp, line 15, as _ZN10Qt3DRender6Render4JobsEv
namespace Qt3DRender {
namespace Render {
inline Q_LOGGING_CATEGORY(Jobs, "Qt3D.Renderer.Jobs", QtWarningMsg)
}  // namespace Render
}  // namespace Qt3DRender

//  from ../qt3d/src/render/geometry/qmesh.cpp, line 37, as local:qmesh.cpp:geometryLoader
namespace Qt3DRender {
Q_GLOBAL_STATIC_WITH_ARGS(QFactoryLoader, geometryLoader, (QGeometryLoaderFactory_iid, QLatin1String("/geometryloaders"), Qt::CaseInsensitive))
}  // namespace Qt3DRender

//  from ../qt3d/src/render/geometry/qmesh.cpp, line 247, as _ZN10Qt3DRender17MeshLoaderFunctorC1EPNS_5QMeshERK10QByteArray
namespace Qt3DRender {
using namespace Qt3DCore;
inline MeshLoaderFunctor::MeshLoaderFunctor(QMesh *mesh, const QByteArray &sourceData)
    : QGeometryFactory()
    , m_mesh(mesh->id())
    , m_sourcePath(mesh->source())
    , m_meshName(mesh->meshName())
    , m_sourceData(sourceData)
    , m_nodeManagers(nullptr)
    , m_downloaderService(nullptr)
    , m_status(QMesh::None)
{
}
}  // namespace Qt3DRender

//  from ../qt3d/src/render/geometry/qmesh.cpp, line 262, as _ZN10Qt3DRender17MeshLoaderFunctorclEv
namespace Qt3DRender {
using namespace Qt3DCore;
inline Qt3DCore::QGeometry *MeshLoaderFunctor::operator()()
{
    m_status = QMesh::Loading;

    if (m_sourcePath.isEmpty()) {
        qCWarning(Render::Jobs) << Q_FUNC_INFO << "Mesh is empty, nothing to load";
        m_status = QMesh::Error;
        return nullptr;
    }

    QStringList ext;
    if (!Qt3DCore::QDownloadHelperService::isLocal(m_sourcePath)) {
        if (m_sourceData.isEmpty()) {
            if (m_mesh) {
                // Output a warning in the case a user is calling the functor directly
                // in the frontend
                if (m_nodeManagers == nullptr || m_downloaderService == nullptr) {
                    qWarning() << "Mesh source points to a remote URL. Remotes meshes can only be loaded if the geometry is processed by the Qt3DRender backend";
                    m_status = QMesh::Error;
                    return nullptr;
                }
                Qt3DCore::QDownloadRequestPtr request(new MeshDownloadRequest(m_mesh, m_sourcePath, m_nodeManagers));
                m_downloaderService->submitRequest(request);
            }
            return nullptr;
        }

#if QT_CONFIG(mimetype)
        QMimeDatabase db;
        QMimeType mtype = db.mimeTypeForData(m_sourceData);
        if (mtype.isValid()) {
            ext = mtype.suffixes();
        }
#endif
        QFileInfo finfo(m_sourcePath.path());
        ext << finfo.suffix();
        ext.removeAll(QLatin1String(""));
        if (!ext.contains(QLatin1String("obj")))
            ext << QLatin1String("obj");
    } else {
        QString filePath = Qt3DCore::QUrlHelper::urlToLocalFileOrQrc(m_sourcePath);
        QFileInfo finfo(filePath);
        if (finfo.suffix().isEmpty())
            ext << QLatin1String("obj");
        else
            ext << finfo.suffix();
    }

    QScopedPointer<QGeometryLoaderInterface> loader;
    for (const QString &e: std::as_const(ext)) {
        loader.reset(qLoadPlugin<QGeometryLoaderInterface, QGeometryLoaderFactory>(geometryLoader(), e));
        if (loader)
            break;
    }
    if (!loader) {
        qCWarning(Render::Jobs, "unsupported format encountered (%s)", qPrintable(ext.join(QLatin1String(", "))));
        m_status = QMesh::Error;
        return nullptr;
    }

    if (m_sourceData.isEmpty()) {
        QString filePath = Qt3DCore::QUrlHelper::urlToLocalFileOrQrc(m_sourcePath);
        QFile file(filePath);
        if (!file.open(QIODevice::ReadOnly)) {
            qCDebug(Render::Jobs) << "Could not open file" << filePath << "for reading";
            m_status = QMesh::Error;
            return nullptr;
        }

        if (loader->load(&file, m_meshName)) {
            Qt3DCore::QGeometry *geometry = loader->geometry();
            m_status = geometry != nullptr ? QMesh::Ready : QMesh::Error;
            return geometry;
        }
        qCWarning(Render::Jobs) << Q_FUNC_INFO << "Mesh loading failure for:" << filePath;
    } else {
        QT_PREPEND_NAMESPACE(QBuffer) buffer(&m_sourceData);
        if (!buffer.open(QIODevice::ReadOnly)) {
            m_status = QMesh::Error;
            return nullptr;
        }

        if (loader->load(&buffer, m_meshName)) {
            Qt3DCore::QGeometry *geometry = loader->geometry();
            m_status = geometry != nullptr ? QMesh::Ready : QMesh::Error;
            return geometry;
        }

        qCWarning(Render::Jobs) << Q_FUNC_INFO << "Mesh loading failure for:" << m_sourcePath;
    }

    return nullptr;
}
}  // namespace Qt3DRender

//  from ../qt3d/src/render/geometry/qmesh.cpp, line 374, as _ZN10Qt3DRender19MeshDownloadRequestC1EN8Qt3DCore7QNodeIdE4QUrlPNS_6Render12NodeManagersE
namespace Qt3DRender {
using namespace Qt3DCore;
inline MeshDownloadRequest::MeshDownloadRequest(Qt3DCore::QNodeId mesh, QUrl source, Render::NodeManagers *managers)
    : Qt3DCore::QDownloadRequest(source)
    , m_mesh(mesh)
    , m_nodeManagers(managers)
{
}
}  // namespace Qt3DRender

//  from ../qt3d/src/render/geometry/qmesh.cpp, line 383, as _ZN10Qt3DRender19MeshDownloadRequest11onCompletedEv
namespace Qt3DRender {
using namespace Qt3DCore;
inline void MeshDownloadRequest::onCompleted()
{
    if (cancelled() || !succeeded())
        return;

    if (!m_nodeManagers)
        return;

    Render::GeometryRenderer *renderer = m_nodeManagers->geometryRendererManager()->lookupResource(m_mesh);
    if (!renderer)
        return;

    QGeometryFactoryPtr geometryFactory = renderer->geometryFactory();
    if (!geometryFactory.isNull() && geometryFactory->id() == Qt3DCore::functorTypeId<MeshLoaderFunctor>()) {
        QSharedPointer<MeshLoaderFunctor> functor = qSharedPointerCast<MeshLoaderFunctor>(geometryFactory);

        // We make sure we are setting the result for the right request
        // (the functor for the mesh could have changed in the meantime)
        if (m_url == functor->sourcePath()) {
            functor->setSourceData(m_data);

            // mark the component as dirty so that the functor runs again in the correct job
            m_nodeManagers->geometryRendererManager()->addDirtyGeometryRenderer(m_mesh);
        }
    }
}
}  // namespace Qt3DRender

//  -----------------------------------------------------------------------

//  Qt3DRender::MeshLoaderFunctor::MeshLoaderFunctor(QMesh *mesh, const
//      QByteArray &sourceData)
extern "C" Q_DECL_EXPORT
Qt3DRender::MeshLoaderFunctor *ritual_ZN10Qt3DRender17MeshLoaderFunctorC1EPNS_5QMeshERK10QByteArray(
    Qt3DRender::QMesh *mesh,
    const QByteArray *sourceData) {
  return new Qt3DRender::MeshLoaderFunctor(mesh, *sourceData);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::MeshLoaderFunctor, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_MeshLoaderFunctor() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::MeshLoaderFunctor>());
}
