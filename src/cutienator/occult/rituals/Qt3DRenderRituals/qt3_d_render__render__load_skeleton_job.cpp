//  Written by hand on 2026-11-25 from
//  Qt3DRender/6.12.0/Qt3DRender/private/loadskeletonjob_p.h, Qt 6.12.0,
//  from Qt's source. Kept as it is when the generator runs again.
//  Qt's library offers nothing of this class by name: only its inline
//  and virtual functions are called, through the object.
//  Not written: the constructor, the other protected functions (not
//  exported), 'd_func' (its private class is not complete in any header
//  Qt installs).
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/loadskeletonjob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void Qt3DRender::Render::LoadSkeletonJob::setNodeManagers(NodeManagers
//      *nodeManagers)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15LoadSkeletonJob15setNodeManagersEPNS0_12NodeManagersE(
    Qt3DRender::Render::LoadSkeletonJob *self,
    Qt3DRender::Render::NodeManagers *nodeManagers) {
  self->setNodeManagers(nodeManagers);
}

//  void Qt3DRender::Render::LoadSkeletonJob::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15LoadSkeletonJob3runEv(
    Qt3DRender::Render::LoadSkeletonJob *self) {
  self->run();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member NodeManagers *
//      Qt3DRender::Render::LoadSkeletonJob::m_nodeManagers
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_get_10Qt3DRender6Render15LoadSkeletonJob14m_nodeManagers(
    Qt3DRender::Render::LoadSkeletonJob *self) {
  return self->m_nodeManagers;
}

//  writes the data member NodeManagers *
//      Qt3DRender::Render::LoadSkeletonJob::m_nodeManagers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15LoadSkeletonJob14m_nodeManagers(
    Qt3DRender::Render::LoadSkeletonJob *self,
    Qt3DRender::Render::NodeManagers *value) {
  self->m_nodeManagers = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <Qt3DRender/private/skeletondata_p.h>
#include <QtCore/qstring.h>
#include <Qt3DCore/Qt3DCore>
#include <Qt3DCore/private/sqt_p.h>
#include <QtGui/qmatrix4x4.h>
#include <Qt3DCore/qnodeid.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/loadskeletonjob_p.h>
#include <Qt3DCore/qjoint.h>
#include <Qt3DCore/qabstractskeleton.h>
#include <Qt3DCore/qskeletonloader.h>
#include <Qt3DCore/private/qabstractskeleton_p.h>
#include <Qt3DCore/private/qabstractnodefactory_p.h>
#include <Qt3DCore/private/qaspectmanager_p.h>
#include <Qt3DCore/private/qskeletonloader_p.h>
#include <Qt3DCore/private/qurlhelper_p.h>
#include <Qt3DRender/private/managers_p.h>
#include <Qt3DRender/private/nodemanagers_p.h>
#include <Qt3DRender/private/job_common_p.h>
#include <Qt3DRender/private/gltfskeletonloader_p.h>
#include <Qt3DRender/private/renderlogging_p.h>
#include <QtCore/QCoreApplication>
#include <QtCore/QFileInfo>
#include <Qt3DRender/private/skeletondata_p.h>
#include <Qt3DRender/private/gltfskeletonloader_p.h>
#include <QtGui/qopengl.h>
#include <QtCore/qdir.h>
#include <QtCore/qfile.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qiodevice.h>
#include <QtCore/qjsonarray.h>
#include <QtCore/qjsonobject.h>
#include <QtCore/qjsonvalue.h>
#include <QtCore/qversionnumber.h>
#include <Qt3DRender/private/renderlogging_p.h>
#include <Qt3DCore/private/qmath3d_p.h>
#include <Qt3DCore/private/qloadgltf_p.h>
#include <QtGui/qquaternion.h>
#include <QtCore/qloggingcategory.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 28, as local:gltfskeletonloader.cpp:jsonArrayToSqt
namespace {
inline void jsonArrayToSqt(const QJsonArray &jsonArray, Qt3DCore::Sqt &sqt)
{
    Q_ASSERT(jsonArray.size() == 16);
    QMatrix4x4 m;
    float *data = m.data();
    int i = 0;
    for (const auto element : jsonArray)
        *(data + i++) = static_cast<float>(element.toDouble());

    decomposeQMatrix4x4(m, sqt);
}
}  // namespace

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 40, as local:gltfskeletonloader.cpp:jsonArrayToVector3D
namespace {
inline void jsonArrayToVector3D(const QJsonArray &jsonArray, QVector3D &v)
{
    Q_ASSERT(jsonArray.size() == 3);
    v.setX(static_cast<float>(jsonArray.at(0).toDouble()));
    v.setY(static_cast<float>(jsonArray.at(1).toDouble()));
    v.setZ(static_cast<float>(jsonArray.at(2).toDouble()));
}
}  // namespace

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 48, as local:gltfskeletonloader.cpp:jsonArrayToQuaternion
namespace {
inline void jsonArrayToQuaternion(const QJsonArray &jsonArray, QQuaternion &q)
{
    Q_ASSERT(jsonArray.size() == 4);
    q.setX(static_cast<float>(jsonArray.at(0).toDouble()));
    q.setY(static_cast<float>(jsonArray.at(1).toDouble()));
    q.setZ(static_cast<float>(jsonArray.at(2).toDouble()));
    q.setScalar(static_cast<float>(jsonArray.at(3).toDouble()));
}
}  // namespace

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 62, as local:gltfskeletonloader.cpp:KEY_ACCESSORS
#define KEY_ACCESSORS               QLatin1String("accessors")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 63, as local:gltfskeletonloader.cpp:KEY_ASSET
#define KEY_ASSET                   QLatin1String("asset")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 64, as local:gltfskeletonloader.cpp:KEY_BUFFER
#define KEY_BUFFER                  QLatin1String("buffer")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 65, as local:gltfskeletonloader.cpp:KEY_BUFFERS
#define KEY_BUFFERS                 QLatin1String("buffers")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 66, as local:gltfskeletonloader.cpp:KEY_BUFFER_VIEW
#define KEY_BUFFER_VIEW             QLatin1String("bufferView")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 67, as local:gltfskeletonloader.cpp:KEY_BUFFER_VIEWS
#define KEY_BUFFER_VIEWS            QLatin1String("bufferViews")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 68, as local:gltfskeletonloader.cpp:KEY_BYTE_LENGTH
#define KEY_BYTE_LENGTH             QLatin1String("byteLength")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 69, as local:gltfskeletonloader.cpp:KEY_BYTE_OFFSET
#define KEY_BYTE_OFFSET             QLatin1String("byteOffset")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 70, as local:gltfskeletonloader.cpp:KEY_BYTE_STRIDE
#define KEY_BYTE_STRIDE             QLatin1String("byteStride")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 71, as local:gltfskeletonloader.cpp:KEY_CAMERA
#define KEY_CAMERA                  QLatin1String("camera")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 72, as local:gltfskeletonloader.cpp:KEY_CHILDREN
#define KEY_CHILDREN                QLatin1String("children")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 73, as local:gltfskeletonloader.cpp:KEY_COMPONENT_TYPE
#define KEY_COMPONENT_TYPE          QLatin1String("componentType")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 74, as local:gltfskeletonloader.cpp:KEY_COUNT
#define KEY_COUNT                   QLatin1String("count")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 75, as local:gltfskeletonloader.cpp:KEY_JOINTS
#define KEY_JOINTS                  QLatin1String("joints")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 76, as local:gltfskeletonloader.cpp:KEY_INVERSE_BIND_MATRICES
#define KEY_INVERSE_BIND_MATRICES   QLatin1String("inverseBindMatrices")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 77, as local:gltfskeletonloader.cpp:KEY_MATRIX
#define KEY_MATRIX                  QLatin1String("matrix")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 78, as local:gltfskeletonloader.cpp:KEY_MESH
#define KEY_MESH                    QLatin1String("mesh")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 79, as local:gltfskeletonloader.cpp:KEY_NAME
#define KEY_NAME                    QLatin1String("name")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 80, as local:gltfskeletonloader.cpp:KEY_NODES
#define KEY_NODES                   QLatin1String("nodes")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 81, as local:gltfskeletonloader.cpp:KEY_ROTATION
#define KEY_ROTATION                QLatin1String("rotation")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 82, as local:gltfskeletonloader.cpp:KEY_SCALE
#define KEY_SCALE                   QLatin1String("scale")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 83, as local:gltfskeletonloader.cpp:KEY_SKIN
#define KEY_SKIN                    QLatin1String("skin")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 84, as local:gltfskeletonloader.cpp:KEY_SKINS
#define KEY_SKINS                   QLatin1String("skins")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 85, as local:gltfskeletonloader.cpp:KEY_TARGET
#define KEY_TARGET                  QLatin1String("target")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 86, as local:gltfskeletonloader.cpp:KEY_TRANSLATION
#define KEY_TRANSLATION             QLatin1String("translation")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 87, as local:gltfskeletonloader.cpp:KEY_TYPE
#define KEY_TYPE                    QLatin1String("type")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 88, as local:gltfskeletonloader.cpp:KEY_URI
#define KEY_URI                     QLatin1String("uri")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 89, as local:gltfskeletonloader.cpp:KEY_VERSION
#define KEY_VERSION                 QLatin1String("version")

//  from ../qt3d/src/render/jobs/loadskeletonjob.cpp, line 26, as local:loadskeletonjob.cpp:LoadSkeletonJobPrivate
namespace Qt3DRender::Render {
class LoadSkeletonJobPrivate : public Qt3DCore::QAspectJobPrivate
{
public:
    LoadSkeletonJobPrivate() : m_backendSkeleton(nullptr), m_loadedRootJoint(nullptr) { }
    ~LoadSkeletonJobPrivate() override { }

    void postFrame(Qt3DCore::QAspectManager *manager) override;

    Skeleton *m_backendSkeleton;
    Qt3DCore::QJoint* m_loadedRootJoint;
};
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/jobs/loadskeletonjob.cpp, line 239, as local:loadskeletonjob.cpp:LoadSkeletonJobPrivate::postFrame
namespace Qt3DRender::Render {
inline void LoadSkeletonJobPrivate::postFrame(Qt3DCore::QAspectManager *manager)
{
    if (!m_backendSkeleton)
        return;

    using namespace Qt3DCore;
    QAbstractSkeleton *node = qobject_cast<QAbstractSkeleton *>(manager->lookupNode(m_backendSkeleton->peerId()));
    if (!node)
        return;

    QAbstractSkeletonPrivate *dnode = QAbstractSkeletonPrivate::get(node);
    dnode->m_jointCount = m_backendSkeleton->jointCount();
    dnode->m_jointNames = m_backendSkeleton->jointNames();
    dnode->m_localPoses = m_backendSkeleton->localPoses();
    dnode->update();

    QSkeletonLoader *loaderNode = qobject_cast<QSkeletonLoader *>(node);
    if (loaderNode) {
        QSkeletonLoaderPrivate *dloaderNode = static_cast<QSkeletonLoaderPrivate *>(QSkeletonLoaderPrivate::get(loaderNode));
        dloaderNode->setStatus(m_backendSkeleton->status());

        if (m_loadedRootJoint) {
            dloaderNode->setRootJoint(m_loadedRootJoint);
            m_loadedRootJoint = nullptr;
        }
    }
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/jobs/loadskeletonjob.cpp, line 46, as _ZN10Qt3DRender6Render15LoadSkeletonJob3runEv
namespace Qt3DRender::Render {
inline void LoadSkeletonJob::run()
{
    Q_D(LoadSkeletonJob);
    d->m_backendSkeleton = nullptr;

    Skeleton *skeleton = m_nodeManagers->skeletonManager()->data(m_handle);
    if (skeleton != nullptr) {
        d->m_backendSkeleton = skeleton;
        loadSkeleton(skeleton);
    }
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/skeletondata.cpp, line 11, as _ZN10Qt3DRender6Render12SkeletonDataC1Ev
namespace Qt3DRender::Render {
inline SkeletonData::SkeletonData()
{
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 305, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader14createSkeletonERK7QString
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline SkeletonData GLTFSkeletonLoader::createSkeleton(const QString &skeletonName)
{
    if (m_skins.empty()) {
        qCWarning(Jobs, "glTF file does not contain any skins");
        return SkeletonData();
    }

    auto skin = m_skins.begin();
    if (!skeletonName.isNull()) {
        const auto result = std::find_if(m_skins.begin(), m_skins.end(),
            [skeletonName](const Skin &skin) { return skin.name == skeletonName; });
        if (result != m_skins.end())
            skin = result;
    }

    Q_ASSERT(skin != m_skins.end());
    return createSkeletonFromSkin(*skin);
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 289, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader4loadEP9QIODevice
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline bool GLTFSkeletonLoader::load(QIODevice *ioDev)
{
    if (Q_UNLIKELY(!setJSON(qLoadGLTF(ioDev->readAll())))) {
        qCWarning(Jobs, "not a JSON document");
        return false;
    }

    auto file = qobject_cast<QFile*>(ioDev);
    if (file) {
        QFileInfo finfo(file->fileName());
        setBasePath(finfo.dir().absolutePath());
    }

    return parse();
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 285, as _ZN10Qt3DRender6Render18GLTFSkeletonLoaderC1Ev
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::GLTFSkeletonLoader()
{
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/renderlogging.cpp, line 15, as _ZN10Qt3DRender6Render4JobsEv
namespace Qt3DRender::Render {
inline const QLoggingCategory &Jobs()
{
    static const QLoggingCategory category("Qt3D.Renderer.Jobs", QtWarningMsg);
    return category;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 387, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader11setBasePathERK7QString
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline void GLTFSkeletonLoader::setBasePath(const QString &path)
{
    m_basePath = path;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 401, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader5parseEv
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline bool GLTFSkeletonLoader::parse()
{
    // Find the glTF version
    const QJsonObject asset = m_json.object().value(KEY_ASSET).toObject();
    const QString versionString = asset.value(KEY_VERSION).toString();
    const auto version = QVersionNumber::fromString(versionString);
    switch (version.majorVersion()) {
    case 2:
        return parseGLTF2();

    default:
        qWarning() << "Unsupported version of glTF" << versionString;
        return false;
    }
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 392, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader7setJSONERK13QJsonDocument
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline bool GLTFSkeletonLoader::setJSON(const QJsonDocument &json)
{
    if (!json.isObject())
        return false;
    m_json = json;
    cleanup();
    return true;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 324, as _ZNK10Qt3DRender6Render18GLTFSkeletonLoader22createSkeletonFromSkinERKNS1_4SkinE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline SkeletonData GLTFSkeletonLoader::createSkeletonFromSkin(const Skin &skin) const
{
    SkeletonData skel;

    const int jointCount = int(skin.jointNodeIndices.size());
    skel.reserve(jointCount);

    QHash<const Node *, int> jointIndexMap;
    for (int i = 0; i < jointCount; ++i) {
        // Get a pointer to the node for this joint and store it in
        // a map to the JointInfo index. We can later use this to set
        // the parent indices of the joints
        const Node *node = &m_nodes[skin.jointNodeIndices[i]];
        jointIndexMap.insert(node, i);

        JointInfo joint;
        joint.inverseBindPose = inverseBindMatrix(skin, i);
        joint.parentIndex = jointIndexMap.value(&m_nodes[node->parentNodeIndex], -1);
        if (joint.parentIndex == -1 && i != 0)
            qCDebug(Jobs) << "Cannot find parent joint for joint" << i;

        skel.joints.push_back(joint);
        skel.localPoses.push_back(node->localTransform);
        skel.jointNames.push_back(node->name);
    }

    return skel;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/skeletondata.cpp, line 15, as _ZN10Qt3DRender6Render12SkeletonData7reserveEi
namespace Qt3DRender::Render {
inline void SkeletonData::reserve(int size)
{
    joints.reserve(size);
    localPoses.reserve(size);
    jointNames.reserve(size);
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 417, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader10parseGLTF2Ev
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline bool GLTFSkeletonLoader::parseGLTF2()
{
    bool success = true;
    const QJsonArray buffers = m_json.object().value(KEY_BUFFERS).toArray();
    for (const auto bufferValue : buffers)
        success &= processJSONBuffer(bufferValue.toObject());

    const QJsonArray bufferViews = m_json.object().value(KEY_BUFFER_VIEWS).toArray();
    for (const auto bufferViewValue : bufferViews)
        success &= processJSONBufferView(bufferViewValue.toObject());

    const QJsonArray accessors = m_json.object().value(KEY_ACCESSORS).toArray();
    for (const auto accessorValue : accessors)
        success &= processJSONAccessor(accessorValue.toObject());

    const QJsonArray skins = m_json.object().value(KEY_SKINS).toArray();
    for (const auto skinValue : skins)
        success &= processJSONSkin(skinValue.toObject());

    const QJsonArray nodes = m_json.object().value(KEY_NODES).toArray();
    for (const auto nodeValue : nodes)
        success &= processJSONNode(nodeValue.toObject());
    setupNodeParentLinks();

    // TODO: Make a complete GLTF 2 parser by extending to other top level elements:
    // scenes, animations, meshes etc.

    return success;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 447, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader7cleanupEv
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline void GLTFSkeletonLoader::cleanup()
{
    m_accessors.clear();
    m_bufferViews.clear();
    m_bufferDatas.clear();
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 353, as _ZNK10Qt3DRender6Render18GLTFSkeletonLoader17inverseBindMatrixERKNS1_4SkinEi
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline QMatrix4x4 GLTFSkeletonLoader::inverseBindMatrix(const Skin &skin, int jointIndex) const
{
    // Create a matrix and copy the data into it
    RawData rawData = accessorData(skin.inverseBindAccessorIndex, jointIndex);
    QMatrix4x4 m;
    memcpy(m.data(), rawData.data, rawData.byteLength);
    return m;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 512, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader15processJSONNodeERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline bool GLTFSkeletonLoader::processJSONNode(const QJsonObject &json)
{
    Node node(json);

    // TODO: Perform sanity checks

    m_nodes.push_back(node);
    return true;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 502, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader15processJSONSkinERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline bool GLTFSkeletonLoader::processJSONSkin(const QJsonObject &json)
{
    Skin skin(json);

    // TODO: Perform sanity checks

    m_skins.push_back(skin);
    return true;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 454, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader17processJSONBufferERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline bool GLTFSkeletonLoader::processJSONBuffer(const QJsonObject &json)
{
    // Store buffer details and load data into memory
    BufferData buffer(json);
    buffer.data = resolveLocalData(buffer.path);
    if (buffer.data.isEmpty())
        return false;

    m_bufferDatas.push_back(buffer);
    return true;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 492, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader19processJSONAccessorERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline bool GLTFSkeletonLoader::processJSONAccessor(const QJsonObject &json)
{
    AccessorData accessor(json);

    // TODO: Perform sanity checks

    m_accessors.push_back(accessor);
    return true;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 522, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader20setupNodeParentLinksEv
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline void GLTFSkeletonLoader::setupNodeParentLinks()
{
    const size_t nodeCount = m_nodes.size();
    for (size_t i = 0; i < nodeCount; ++i) {
        const Node &node = m_nodes[i];
        const std::vector<int> &childNodeIndices = node.childNodeIndices;
        for (const auto childNodeIndex : childNodeIndices) {
            Q_ASSERT(childNodeIndex < int(m_nodes.size()));
            Node &childNode = m_nodes[size_t(childNodeIndex)];
            Q_ASSERT(childNode.parentNodeIndex == -1);
            childNode.parentNodeIndex = int(i);
        }
    }
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 466, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader21processJSONBufferViewERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline bool GLTFSkeletonLoader::processJSONBufferView(const QJsonObject &json)
{
    BufferView bufferView(json);

    // Perform sanity checks
    const auto bufferIndex = bufferView.bufferIndex;
    if (Q_UNLIKELY(bufferIndex >= int(m_bufferDatas.size()))) {
        qCWarning(Jobs, "Unknown buffer %d when processing buffer view", bufferIndex);
        return false;
    }

    const auto &bufferData = m_bufferDatas[bufferIndex];
    if (bufferView.byteOffset > bufferData.byteLength) {
        qCWarning(Jobs, "Bufferview has offset greater than buffer %d length", bufferIndex);
        return false;
    }

    if (Q_UNLIKELY(bufferView.byteOffset + bufferView.byteLength > bufferData.byteLength)) {
        qCWarning(Jobs, "BufferView extends beyond end of buffer %d", bufferIndex);
        return false;
    }

    m_bufferViews.push_back(bufferView);
    return true;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 362, as _ZNK10Qt3DRender6Render18GLTFSkeletonLoader12accessorDataEii
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::RawData GLTFSkeletonLoader::accessorData(int accessorIndex, int index) const
{
    const AccessorData &accessor = m_accessors[accessorIndex];
    const BufferView &bufferView = m_bufferViews[accessor.bufferViewIndex];
    const BufferData &bufferData = m_bufferDatas[bufferView.bufferIndex];
    const QByteArray &ba = bufferData.data;
    const char *rawData = ba.constData() + bufferView.byteOffset + accessor.byteOffset;

    const uint typeSize = accessorTypeSize(accessor.type);
    const int stride = (accessor.byteStride == 0)
            ? accessor.dataSize * typeSize
            : accessor.byteStride;

    const char* data = rawData + index * stride;
    if (data - rawData > ba.size()) {
        qCWarning(Jobs, "Attempting to access data beyond end of buffer");
        return RawData{ nullptr, 0 };
    }

    const quint64 byteLength = accessor.dataSize * typeSize;
    RawData rd{ data, byteLength };

    return rd;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 97, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferDataC1ERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::BufferData::BufferData(const QJsonObject &json)
    : byteLength(json.value(KEY_BYTE_LENGTH).toInt())
    , path(json.value(KEY_URI).toString())
    , data()
{
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 112, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferViewC1ERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::BufferView::BufferView(const QJsonObject &json)
    : bufferIndex(json.value(KEY_BUFFER).toInt())
    , byteOffset(json.value(KEY_BYTE_OFFSET).toInt())
    , byteLength(json.value(KEY_BYTE_LENGTH).toInt())
    , target(0)
{
    const auto targetValue = json.value(KEY_TARGET);
    if (!targetValue.isUndefined())
        target = targetValue.toInt();
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 132, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader12AccessorDataC1ERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::AccessorData::AccessorData(const QJsonObject &json)
    : bufferViewIndex(json.value(KEY_BUFFER_VIEW).toInt(-1))
    , type(accessorTypeFromJSON(json.value(KEY_COMPONENT_TYPE).toInt()))
    , dataSize(accessorDataSizeFromJson(json.value(KEY_TYPE).toString()))
    , count(json.value(KEY_COUNT).toInt())
    , byteOffset(0)
    , byteStride(0)
{
    const auto byteOffsetValue = json.value(KEY_BYTE_OFFSET);
    if (!byteOffsetValue.isUndefined())
        byteOffset = byteOffsetValue.toInt();
    const auto byteStrideValue = json.value(KEY_BYTE_STRIDE);
    if (!byteStrideValue.isUndefined())
        byteStride = byteStrideValue.toInt();
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 243, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader16accessorTypeSizeEN8Qt3DCore10QAttribute14VertexBaseTypeE
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline uint GLTFSkeletonLoader::accessorTypeSize(QAttribute::VertexBaseType componentType)
{
    switch (componentType) {
    case QAttribute::Byte:
    case QAttribute::UnsignedByte:
         return 1;

    case QAttribute::Short:
    case QAttribute::UnsignedShort:
        return 2;

    case QAttribute::Int:
    case QAttribute::Float:
        return 4;

    default:
        qCWarning(Jobs, "Unhandled accessor data type %d", componentType);
        return 0;
    }
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 175, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader4NodeC1ERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::Node::Node(const QJsonObject &json)
    : localTransform()
    , childNodeIndices()
    , name(json.value(KEY_NAME).toString())
    , parentNodeIndex(-1)
    , cameraIndex(-1)
    , meshIndex(-1)
    , skinIndex(-1)
{
    // Child nodes - we setup the parent links in a later pass
    QJsonArray childNodes = json.value(KEY_CHILDREN).toArray();
    childNodeIndices.reserve(childNodes.size());
    for (const auto childNodeValue : childNodes)
        childNodeIndices.push_back(childNodeValue.toInt());

    // Local transform - matrix or scale, rotation, translation
    const auto matrixValue = json.value(KEY_MATRIX);
    if (!matrixValue.isUndefined()) {
        jsonArrayToSqt(matrixValue.toArray(), localTransform);
    } else {
        const auto scaleValue = json.value(KEY_SCALE);
        const auto rotationValue = json.value(KEY_ROTATION);
        const auto translationValue = json.value(KEY_TRANSLATION);

        if (!scaleValue.isUndefined())
            jsonArrayToVector3D(scaleValue.toArray(), localTransform.scale);

        if (!rotationValue.isUndefined())
            jsonArrayToQuaternion(json.value(KEY_ROTATION).toArray(), localTransform.rotation);

        if (!translationValue.isUndefined())
            jsonArrayToVector3D(json.value(KEY_TRANSLATION).toArray(), localTransform.translation);
    }

    // Referenced objects
    const auto cameraValue = json.value(KEY_CAMERA);
    if (!cameraValue.isUndefined())
        cameraIndex = cameraValue.toInt();

    const auto meshValue = json.value(KEY_MESH);
    if (!meshValue.isUndefined())
        meshIndex = meshValue.toInt();

    const auto skinValue = json.value(KEY_SKIN);
    if (!skinValue.isUndefined())
        skinIndex = skinValue.toInt();
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 154, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader4SkinC1ERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::Skin::Skin(const QJsonObject &json)
    : name(json.value(KEY_NAME).toString())
    , inverseBindAccessorIndex(json.value(KEY_INVERSE_BIND_MATRICES).toInt())
{
    QJsonArray jointNodes = json.value(KEY_JOINTS).toArray();
    jointNodeIndices.reserve(jointNodes.size());
    for (const auto jointNodeValue : jointNodes)
        jointNodeIndices.push_back(jointNodeValue.toInt());
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 537, as _ZNK10Qt3DRender6Render18GLTFSkeletonLoader16resolveLocalDataERK7QString
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline QByteArray GLTFSkeletonLoader::resolveLocalData(const QString &path) const
{
    QDir d(m_basePath);
    Q_ASSERT(d.exists());

    QString absPath = d.absoluteFilePath(path);
    QFile f(absPath);
    if (!f.open(QIODevice::ReadOnly))
        return QByteArray();
    return f.readAll();
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 223, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader20accessorTypeFromJSONEi
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline QAttribute::VertexBaseType GLTFSkeletonLoader::accessorTypeFromJSON(int componentType)
{
    if (componentType == GL_BYTE)
        return QAttribute::Byte;
    else if (componentType == GL_UNSIGNED_BYTE)
        return QAttribute::UnsignedByte;
    else if (componentType == GL_SHORT)
        return QAttribute::Short;
    else if (componentType == GL_UNSIGNED_SHORT)
        return QAttribute::UnsignedShort;
    else if (componentType == GL_UNSIGNED_INT)
        return QAttribute::UnsignedInt;
    else if (componentType == GL_FLOAT)
        return QAttribute::Float;

    // There shouldn't be an invalid case here
    qCWarning(Jobs, "unsupported accessor type %d", componentType);
    return QAttribute::Float;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 264, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader24accessorDataSizeFromJsonERK7QString
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline uint GLTFSkeletonLoader::accessorDataSizeFromJson(const QString &type)
{
    QString typeName = type.toUpper();
    if (typeName == QLatin1String("SCALAR"))
        return 1;
    if (typeName == QLatin1String("VEC2"))
        return 2;
    if (typeName == QLatin1String("VEC3"))
        return 3;
    if (typeName == QLatin1String("VEC4"))
        return 4;
    if (typeName == QLatin1String("MAT2"))
        return 4;
    if (typeName == QLatin1String("MAT3"))
        return 9;
    if (typeName == QLatin1String("MAT4"))
        return 16;

    return 0;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/jobs/loadskeletonjob.cpp, line 38, as _ZN10Qt3DRender6Render15LoadSkeletonJobC1ERKN8Qt3DCore7QHandleINS0_8SkeletonEEE
namespace Qt3DRender::Render {
inline LoadSkeletonJob::LoadSkeletonJob(const HSkeleton &handle)
    : QAspectJob(*new LoadSkeletonJobPrivate)
    , m_handle(handle)
    , m_nodeManagers(nullptr)
{
    SET_JOB_RUN_STAT_TYPE(this, JobTypes::LoadSkeleton, 0)
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/jobs/loadskeletonjob.cpp, line 58, as _ZN10Qt3DRender6Render15LoadSkeletonJob12loadSkeletonEPNS0_8SkeletonE
namespace Qt3DRender::Render {
inline void LoadSkeletonJob::loadSkeleton(Skeleton *skeleton)
{
    qCDebug(Jobs) << Q_FUNC_INFO << skeleton->source();
    skeleton->clearData();

    // Load the data
    switch (skeleton->dataType()) {
    case Skeleton::File:
        loadSkeletonFromUrl(skeleton);
        break;

    case Skeleton::Data:
        loadSkeletonFromData(skeleton);
        break;

    default:
        Q_UNREACHABLE();
    }

    // If using a loader inform the frontend of the status change.
    // Don't bother if asked to create frontend joints though. When
    // the backend gets notified of those joints we'll update the
    // status at that point.
    if (skeleton->dataType() == Skeleton::File && !skeleton->createJoints()) {
        if (skeleton->jointCount() == 0)
            skeleton->setStatus(Qt3DCore::QSkeletonLoader::Error);
        else
            skeleton->setStatus(Qt3DCore::QSkeletonLoader::Ready);
    }

    qCDebug(Jobs) << "Loaded skeleton data:" << *skeleton;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/jobs/loadskeletonjob.cpp, line 91, as _ZN10Qt3DRender6Render15LoadSkeletonJob19loadSkeletonFromUrlEPNS0_8SkeletonE
namespace Qt3DRender::Render {
inline void LoadSkeletonJob::loadSkeletonFromUrl(Skeleton *skeleton)
{
    Q_D(LoadSkeletonJob);

    using namespace Qt3DCore;

    // TODO: Handle remote files
    QString filePath = Qt3DCore::QUrlHelper::urlToLocalFileOrQrc(skeleton->source());
    QFileInfo info(filePath);
    if (!info.exists()) {
        qWarning() << "Could not open skeleton file:" << filePath;
        skeleton->setStatus(Qt3DCore::QSkeletonLoader::Error);
        return;
    }

    QFile file(filePath);
    if (!file.open(QIODevice::ReadOnly)) {
        qWarning() << "Could not open skeleton file:" << filePath;
        skeleton->setStatus(QSkeletonLoader::Error);
        return;
    }

    // TODO: Make plugin based for more file type support. For now gltf or native
    const QString ext = info.suffix();
    SkeletonData skeletonData;
    if (ext == QLatin1String("gltf")) {
        GLTFSkeletonLoader loader;
        loader.load(&file);
        skeletonData = loader.createSkeleton(skeleton->name());

        // If the user has requested it, create the frontend nodes for the joints
        // and send them to the (soon to be owning) QSkeletonLoader.
        if (skeleton->createJoints()) {
            QJoint *rootJoint = createFrontendJoints(skeletonData);
            if (!rootJoint) {
                qWarning() << "Failed to create frontend joints";
                skeleton->setStatus(QSkeletonLoader::Error);
                return;
            }

            // Move the QJoint tree to the main thread and notify the
            // corresponding QSkeletonLoader
            const auto appThread = QCoreApplication::instance()->thread();
            rootJoint->moveToThread(appThread);

            d->m_loadedRootJoint = rootJoint;

            // Clear the skeleton data. It will be recreated from the
            // frontend joints. A little bit inefficient but ensures
            // that joints created this way and via QSkeleton go through
            // the same code path.
            skeletonData = SkeletonData();
        }
    } else if (ext == QLatin1String("json")) {
        // TODO: Support native skeleton type
    } else {
        qWarning() << "Unknown skeleton file type:" << ext;
        skeleton->setStatus(QSkeletonLoader::Error);
        return;
    }

    skeleton->setSkeletonData(skeletonData);
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/jobs/loadskeletonjob.cpp, line 155, as _ZN10Qt3DRender6Render15LoadSkeletonJob20loadSkeletonFromDataEPNS0_8SkeletonE
namespace Qt3DRender::Render {
inline void LoadSkeletonJob::loadSkeletonFromData(Skeleton *skeleton)
{
    // Recurse down through the joint hierarchy and process it into
    // the vector of joints used within SkeletonData. The recursion
    // ensures that a parent always appears before its children in
    // the vector of JointInfo objects.
    //
    // In addition, we set up a mapping from the joint ids to the
    // index of the corresponding JointInfo object in the vector.
    // This will allow us to easily update entries in the vector of
    // JointInfos when a Joint node marks itself as dirty.
    const int rootParentIndex = -1;
    auto skeletonData = skeleton->skeletonData();
    processJointHierarchy(skeleton->rootJointId(), rootParentIndex, skeletonData);
    skeleton->setSkeletonData(skeletonData);
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/jobs/loadskeletonjob.cpp, line 172, as _ZNK10Qt3DRender6Render15LoadSkeletonJob20createFrontendJointsERKNS0_12SkeletonDataE
namespace Qt3DRender::Render {
inline Qt3DCore::QJoint *LoadSkeletonJob::createFrontendJoints(const SkeletonData &skeletonData) const
{
    if (skeletonData.joints.isEmpty())
        return nullptr;

    // Create frontend joints from the joint info objects
    QList<Qt3DCore::QJoint *> frontendJoints;
    const qsizetype jointCount = skeletonData.joints.size();
    frontendJoints.reserve(jointCount);
    for (qsizetype i = 0; i < jointCount; ++i) {
        const QMatrix4x4 &inverseBindMatrix = skeletonData.joints[i].inverseBindPose;
        const QString &jointName = skeletonData.jointNames[i];
        const Qt3DCore::Sqt &localPose = skeletonData.localPoses[i];
        frontendJoints.push_back(createFrontendJoint(jointName, localPose, inverseBindMatrix));
    }

    // Now go through and resolve the parent for each joint
    for (qsizetype i = 0; i < frontendJoints.size(); ++i) {
        const auto parentIndex = skeletonData.joints[i].parentIndex;
        if (parentIndex == -1)
            continue;

        // It's not enough to just set up the QObject parent-child relationship.
        // We need to explicitly add the child to the parent's list of joints so
        // that information is then propagated to the backend.
        frontendJoints[parentIndex]->addChildJoint(frontendJoints[i]);
    }

    return frontendJoints[0];
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/jobs/loadskeletonjob.cpp, line 203, as _ZNK10Qt3DRender6Render15LoadSkeletonJob19createFrontendJointERK7QStringRKN8Qt3DCore3SqtERK10QMatrix4x4
namespace Qt3DRender::Render {
inline Qt3DCore::QJoint *LoadSkeletonJob::createFrontendJoint(const QString &jointName,
                                                       const Qt3DCore::Sqt &localPose,
                                                       const QMatrix4x4 &inverseBindMatrix) const
{
    auto joint = Qt3DCore::QAbstractNodeFactory::createNode<Qt3DCore::QJoint>("QJoint");
    joint->setTranslation(localPose.translation);
    joint->setRotation(localPose.rotation);
    joint->setScale(localPose.scale);
    joint->setInverseBindMatrix(inverseBindMatrix);
    joint->setName(jointName);
    return joint;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/jobs/loadskeletonjob.cpp, line 216, as _ZN10Qt3DRender6Render15LoadSkeletonJob21processJointHierarchyEN8Qt3DCore7QNodeIdEiRNS0_12SkeletonDataE
namespace Qt3DRender::Render {
inline void LoadSkeletonJob::processJointHierarchy(Qt3DCore::QNodeId jointId,
                                            int parentJointIndex,
                                            SkeletonData &skeletonData)
{
    // Lookup the joint, create a JointInfo, and add an entry to the index map
    Joint *joint = m_nodeManagers->jointManager()->lookupResource(jointId);
    Q_ASSERT(joint);
    joint->setOwningSkeleton(m_handle);
    const JointInfo jointInfo(joint, parentJointIndex);
    skeletonData.joints.push_back(jointInfo);
    skeletonData.localPoses.push_back(joint->localPose());
    skeletonData.jointNames.push_back(joint->name());

    const qsizetype jointIndex = skeletonData.joints.size() - 1;
    const HJoint jointHandle = m_nodeManagers->jointManager()->lookupHandle(jointId);
    skeletonData.jointIndices.insert(jointHandle, jointIndex);

    // Recurse to the children
    const auto childIds = joint->childJointIds();
    for (const auto &childJointId : childIds)
        processJointHierarchy(childJointId, jointIndex, skeletonData);
}
}  // namespace Qt3DRender::Render

//  -----------------------------------------------------------------------

//  void Qt3DRender::Render::LoadSkeletonJob::loadSkeletonFromData(Skeleton
//      *skeleton)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15LoadSkeletonJob20loadSkeletonFromDataEPNS0_8SkeletonE(
    Qt3DRender::Render::LoadSkeletonJob *self,
    Qt3DRender::Render::Skeleton *skeleton) {
  self->loadSkeletonFromData(skeleton);
}

//  Qt3DCore::QJoint
//      *Qt3DRender::Render::LoadSkeletonJob::createFrontendJoints(const
//      SkeletonData &skeletonData) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QJoint *ritual_ZNK10Qt3DRender6Render15LoadSkeletonJob20createFrontendJointsERKNS0_12SkeletonDataE(
    const Qt3DRender::Render::LoadSkeletonJob *self,
    const Qt3DRender::Render::SkeletonData *skeletonData) {
  return self->createFrontendJoints(*skeletonData);
}

//  Qt3DCore::QJoint
//      *Qt3DRender::Render::LoadSkeletonJob::createFrontendJoint(const
//      QString &jointName, const Qt3DCore::Sqt &localPose, const QMatrix4x4
//      &inverseBindMatrix) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QJoint *ritual_ZNK10Qt3DRender6Render15LoadSkeletonJob19createFrontendJointERK7QStringRKN8Qt3DCore3SqtERK10QMatrix4x4(
    const Qt3DRender::Render::LoadSkeletonJob *self,
    const QString *jointName,
    const Qt3DCore::Sqt *localPose,
    const QMatrix4x4 *inverseBindMatrix) {
  return self->createFrontendJoint(
      *jointName,
      *localPose,
      *inverseBindMatrix);
}

//  void Qt3DRender::Render::LoadSkeletonJob::processJointHierarchy(Qt3DCore:
//      :QNodeId jointId, int parentJointIndex, SkeletonData &skeletonData)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15LoadSkeletonJob21processJointHierarchyEN8Qt3DCore7QNodeIdEiRNS0_12SkeletonDataE(
    Qt3DRender::Render::LoadSkeletonJob *self,
    const Qt3DCore::QNodeId *jointId,
    int parentJointIndex,
    Qt3DRender::Render::SkeletonData *skeletonData) {
  self->processJointHierarchy(*jointId, parentJointIndex, *skeletonData);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Qt3DRender::Render::LoadSkeletonJob::loadSkeleton(Skeleton
//      *skeleton)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15LoadSkeletonJob12loadSkeletonEPNS0_8SkeletonE(
    Qt3DRender::Render::LoadSkeletonJob *self,
    Qt3DRender::Render::Skeleton *skeleton) {
  self->loadSkeleton(skeleton);
}

//  void Qt3DRender::Render::LoadSkeletonJob::loadSkeletonFromUrl(Skeleton
//      *skeleton)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15LoadSkeletonJob19loadSkeletonFromUrlEPNS0_8SkeletonE(
    Qt3DRender::Render::LoadSkeletonJob *self,
    Qt3DRender::Render::Skeleton *skeleton) {
  self->loadSkeletonFromUrl(skeleton);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::LoadSkeletonJob, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_LoadSkeletonJob() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::LoadSkeletonJob>());
}
