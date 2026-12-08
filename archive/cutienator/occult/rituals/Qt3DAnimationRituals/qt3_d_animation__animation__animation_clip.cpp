//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationclip_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/animationclip_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <Qt3DCore/qnodeid.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/backendnode_p.h>
#include <Qt3DCore/qnode.h>
#include <Qt3DCore/private/qbackendnode_p.h>
#include <Qt3DAnimation/private/animationclip_p.h>
#include <Qt3DAnimation/qanimationclip.h>
#include <Qt3DAnimation/qanimationcliploader.h>
#include <Qt3DAnimation/private/qanimationclip_p.h>
#include <Qt3DAnimation/private/qanimationcliploader_p.h>
#include <Qt3DAnimation/private/animationlogging_p.h>
#include <Qt3DAnimation/private/managers_p.h>
#include <Qt3DAnimation/private/gltfimporter_p.h>
#include <Qt3DCore/private/qurlhelper_p.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qfile.h>
#include <QtCore/qjsonarray.h>
#include <QtCore/qjsondocument.h>
#include <QtCore/qjsonobject.h>
#include <QtCore/qurlquery.h>
#include <Qt3DAnimation/private/gltfimporter_p.h>
#include <Qt3DCore/private/qloadgltf_p.h>
#include <Qt3DAnimation/private/animationlogging_p.h>
#include <Qt3DAnimation/private/fcurve_p.h>
#include <Qt3DAnimation/private/keyframe_p.h>
#include <QtGui/qopengl.h>
#include <QtGui/qquaternion.h>
#include <QtGui/qvector2d.h>
#include <QtGui/qvector3d.h>
#include <QtGui/qvector4d.h>
#include <QtCore/qdir.h>
#include <QtCore/qfile.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qiodevice.h>
#include <QtCore/qversionnumber.h>
#include <QtCore/qloggingcategory.h>
#include <Qt3DAnimation/private/fcurve_p.h>
#include <Qt3DAnimation/private/bezierevaluator_p.h>
#include <QtCore/qjsonarray.h>
#include <QtCore/qjsonobject.h>
#include <QtCore/QLatin1String>
#include <Qt3DAnimation/private/handler_p.h>
#include <Qt3DAnimation/private/managers_p.h>
#include <Qt3DAnimation/private/loadanimationclipjob_p.h>
#include <Qt3DAnimation/private/findrunningclipanimatorsjob_p.h>
#include <Qt3DAnimation/private/evaluateclipanimatorjob_p.h>
#include <Qt3DAnimation/private/buildblendtreesjob_p.h>
#include <Qt3DAnimation/private/evaluateblendclipanimatorjob_p.h>
#include <Qt3DAnimation/private/animationlogging_p.h>
#include <Qt3DAnimation/private/buildblendtreesjob_p.h>
#include <Qt3DAnimation/private/evaluateblendclipanimatorjob_p.h>
#include <Qt3DCore/private/qaspectjob_p.h>
#include <Qt3DCore/private/vector_helper_p.h>
#include <Qt3DAnimation/private/functionrangefinder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 23, as local:animationclip.cpp:ANIMATION_INDEX_KEY
#define ANIMATION_INDEX_KEY     QLatin1String("animationIndex")

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 24, as local:animationclip.cpp:ANIMATION_NAME_KEY
#define ANIMATION_NAME_KEY      QLatin1String("animationName")

//  from ../qt3d/src/animation/backend/backendnode.cpp, line 13, as _ZN13Qt3DAnimation9Animation11BackendNodeC2EN8Qt3DCore12QBackendNode4ModeE
namespace Qt3DAnimation::Animation {
inline BackendNode::BackendNode(Mode mode)
    : Qt3DCore::QBackendNode(mode)
    , m_handler(nullptr)
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/backendnode.cpp, line 19, as _ZN13Qt3DAnimation9Animation11BackendNodeD2Ev
namespace Qt3DAnimation::Animation {
inline BackendNode::~BackendNode()
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 64, as _ZN13Qt3DAnimation9Animation13AnimationClip16syncFromFrontEndEPKN8Qt3DCore5QNodeEb
namespace Qt3DAnimation::Animation {
inline void AnimationClip::syncFromFrontEnd(const Qt3DCore::QNode *frontEnd, bool firstTime)
{
    BackendNode::syncFromFrontEnd(frontEnd, firstTime);
    const QAbstractAnimationClip *node = qobject_cast<const QAbstractAnimationClip *>(frontEnd);
    if (!node)
        return;

    const QAnimationClip *clipNode = qobject_cast<const QAnimationClip *>(frontEnd);
    if (clipNode) {
        if (firstTime)
            m_dataType = Data;
        Q_ASSERT(m_dataType == Data);
        if (m_clipData != clipNode->clipData()) {
            m_clipData = clipNode->clipData();
            if (m_clipData.isValid())
                setDirty(Handler::AnimationClipDirty);
        }
    }

    const QAnimationClipLoader *loaderNode = qobject_cast<const QAnimationClipLoader *>(frontEnd);
    if (loaderNode) {
        if (firstTime)
            m_dataType = File;
        Q_ASSERT(m_dataType == File);
        if (m_source != loaderNode->source()) {
            m_source = loaderNode->source();
            if (!m_source.isEmpty())
                setDirty(Handler::AnimationClipDirty);
        }
    }
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/backendnode.cpp, line 28, as _ZN13Qt3DAnimation9Animation11BackendNode8setDirtyENS0_7Handler9DirtyFlagE
namespace Qt3DAnimation::Animation {
inline void BackendNode::setDirty(Handler::DirtyFlag flag)
{
    Q_ASSERT(m_handler);
    m_handler->setDirty(flag, peerId());
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/animationlogging.cpp, line 13, as _ZN13Qt3DAnimation9Animation4JobsEv
namespace Qt3DAnimation::Animation {
inline const QLoggingCategory &Jobs()
{
    static const QLoggingCategory category("Qt3D.Animation.Jobs", QtWarningMsg);
    return category;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/fcurve.cpp, line 220, as _ZN13Qt3DAnimation9Animation7Channel15setFromQChannelERKNS_8QChannelE
namespace Qt3DAnimation::Animation {
inline void Channel::setFromQChannel(const QChannel &qch)
{
    name = qch.name();
    jointIndex = qch.jointIndex();
    channelComponents.resize(qch.channelComponentCount());
    qsizetype i = 0;
    for (const auto &frontendChannelComponent : qch)
        channelComponents[i++].setFromQChannelComponent(frontendChannelComponent);
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/fcurve.cpp, line 121, as _ZNK13Qt3DAnimation9Animation6FCurve7endTimeEv
namespace Qt3DAnimation::Animation {
inline float FCurve::endTime() const
{
    if (!m_localTimes.isEmpty())
        return m_localTimes.last();
    return 0.0f;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/backendnode.cpp, line 34, as _ZN13Qt3DAnimation9Animation11BackendNode16syncFromFrontEndEPKN8Qt3DCore5QNodeEb
namespace Qt3DAnimation::Animation {
inline void BackendNode::syncFromFrontEnd(const Qt3DCore::QNode *frontEnd, bool firstTime)
{
    Q_UNUSED(firstTime);

    d_ptr->setEnabled(frontEnd->isEnabled());
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/handler.cpp, line 45, as _ZN13Qt3DAnimation9Animation7Handler8setDirtyENS1_9DirtyFlagEN8Qt3DCore7QNodeIdE
namespace Qt3DAnimation::Animation {
inline void Handler::setDirty(DirtyFlag flag, Qt3DCore::QNodeId nodeId)
{
    switch (flag) {
    case AnimationClipDirty: {
        QMutexLocker lock(&m_mutex);
        const auto handle = m_animationClipLoaderManager->lookupHandle(nodeId);
        if (!m_dirtyAnimationClips.contains(handle))
            m_dirtyAnimationClips.push_back(handle);
        break;
    }

    case ChannelMappingsDirty: {
        break;
    }

    case ClipAnimatorDirty: {
        QMutexLocker lock(&m_mutex);
        const auto handle = m_clipAnimatorManager->lookupHandle(nodeId);
        if (!m_dirtyClipAnimators.contains(handle))
            m_dirtyClipAnimators.push_back(handle);
        break;
    }

    case BlendedClipAnimatorDirty: {
        QMutexLocker lock(&m_mutex);
        const HBlendedClipAnimator handle = m_blendedClipAnimatorManager->lookupHandle(nodeId);
        if (!m_dirtyBlendedAnimators.contains(handle))
            m_dirtyBlendedAnimators.push_back(handle);
        break;
    }
    }
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/fcurve.cpp, line 198, as _ZN13Qt3DAnimation9Animation16ChannelComponent24setFromQChannelComponentERKNS_17QChannelComponentE
namespace Qt3DAnimation::Animation {
inline void ChannelComponent::setFromQChannelComponent(const QChannelComponent &qcc)
{
    name = qcc.name();
    fcurve.setFromQChannelComponent(qcc);
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/fcurve.cpp, line 16, as _ZN13Qt3DAnimation9Animation6FCurveC1Ev
namespace Qt3DAnimation::Animation {
inline FCurve::FCurve()
    : m_rangeFinder(&m_localTimes)
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/functionrangefinder.cpp, line 39, as _ZN13Qt3DAnimation9Animation19FunctionRangeFinderC1EP5QListIfE
namespace Qt3DAnimation::Animation {
inline FunctionRangeFinder::FunctionRangeFinder(QList<float> *x)
    : m_x(x)
    , m_previousLowerBound(0)
    , m_correlated(0)
    , m_rangeSize(2)
    , m_correlationThreshold(1)
    , m_ascending(true)
{
    updateAutomaticCorrelationThreshold();
    if (!m_x->isEmpty())
        m_ascending = (m_x->last() >= m_x->first());
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/fcurve.cpp, line 172, as _ZN13Qt3DAnimation9Animation6FCurve24setFromQChannelComponentERKNS_17QChannelComponentE
namespace Qt3DAnimation::Animation {
inline void FCurve::setFromQChannelComponent(const QChannelComponent &qcc)
{
    clearKeyframes();

    for (const auto &frontendKeyFrame : qcc) {
        // Extract the keyframe local time and value
        const float localTime = frontendKeyFrame.coordinates()[0];

        Keyframe keyFrame;
        keyFrame.interpolation = frontendKeyFrame.interpolationType();
        keyFrame.value = frontendKeyFrame.coordinates()[1];
        keyFrame.leftControlPoint = frontendKeyFrame.leftControlPoint();
        keyFrame.rightControlPoint = frontendKeyFrame.rightControlPoint();
        appendKeyframe(localTime, keyFrame);
    }

    // TODO: Ensure beziers have no loops or cusps by scaling the control points
    // back so they do not interset.
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/fcurve.cpp, line 128, as _ZN13Qt3DAnimation9Animation6FCurve14appendKeyframeEfRKNS0_8KeyframeE
namespace Qt3DAnimation::Animation {
inline void FCurve::appendKeyframe(float localTime, const Keyframe &keyframe)
{
    m_localTimes.append(localTime);
    m_keyframes.append(keyframe);
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 29, as _ZN13Qt3DAnimation9Animation13AnimationClipC1Ev
namespace Qt3DAnimation::Animation {
inline AnimationClip::AnimationClip()
    : BackendNode(ReadWrite)
    , m_source()
    , m_status(QAnimationClipLoader::NotReady)
    , m_clipData()
    , m_dataType(Unknown)
    , m_name()
    , m_channels()
    , m_duration(0.0f)
    , m_channelComponentCount(0)
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 42, as _ZN13Qt3DAnimation9Animation13AnimationClip7cleanupEv
namespace Qt3DAnimation::Animation {
inline void AnimationClip::cleanup()
{
    setEnabled(false);
    m_handler = nullptr;
    m_source.clear();
    m_clipData.clearChannels();
    m_status = QAnimationClipLoader::NotReady;
    m_dataType = Unknown;
    m_channels.clear();
    m_duration = 0.0f;
    m_channelComponentCount = 0;

    clearData();
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 57, as _ZN13Qt3DAnimation9Animation13AnimationClip9setStatusENS_20QAnimationClipLoader6StatusE
namespace Qt3DAnimation::Animation {
inline void AnimationClip::setStatus(QAnimationClipLoader::Status status)
{
    if (status != m_status) {
        m_status = status;
    }
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 265, as _ZN13Qt3DAnimation9Animation13AnimationClip24addDependingClipAnimatorERKN8Qt3DCore7QNodeIdE
namespace Qt3DAnimation::Animation {
inline void AnimationClip::addDependingClipAnimator(const Qt3DCore::QNodeId &id)
{
    QMutexLocker lock(&m_mutex);
    m_dependingAnimators.push_back(id);
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 271, as _ZN13Qt3DAnimation9Animation13AnimationClip31addDependingBlendedClipAnimatorERKN8Qt3DCore7QNodeIdE
namespace Qt3DAnimation::Animation {
inline void AnimationClip::addDependingBlendedClipAnimator(const Qt3DCore::QNodeId &id)
{
    QMutexLocker lock(&m_mutex);
    m_dependingBlendedAnimators.push_back(id);
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 277, as _ZN13Qt3DAnimation9Animation13AnimationClip11setDurationEf
namespace Qt3DAnimation::Animation {
inline void AnimationClip::setDuration(float duration)
{
    if (qFuzzyCompare(duration, m_duration))
        return;

    m_duration = duration;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 285, as _ZNK13Qt3DAnimation9Animation13AnimationClip12channelIndexERK7QStringx
namespace Qt3DAnimation::Animation {
inline qsizetype AnimationClip::channelIndex(const QString &channelName, qsizetype jointIndex) const
{
    const qsizetype channelCount = m_channels.size();
    for (qsizetype i = 0; i < channelCount; ++i) {
        if (m_channels[i].name == channelName
            && (jointIndex == -1 || m_channels[i].jointIndex == jointIndex)) {
            return i;
        }
    }
    return -1;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 307, as _ZNK13Qt3DAnimation9Animation13AnimationClip25channelComponentBaseIndexEx
namespace Qt3DAnimation::Animation {
inline qsizetype AnimationClip::channelComponentBaseIndex(qsizetype channelIndex) const
{
    qsizetype index = 0;
    for (qsizetype i = 0; i < channelIndex; ++i)
        index += m_channels[i].channelComponents.size();
    return index;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 256, as _ZN13Qt3DAnimation9Animation13AnimationClip21loadAnimationFromDataEv
namespace Qt3DAnimation::Animation {
inline void AnimationClip::loadAnimationFromData()
{
    // Reformat data from QAnimationClipData to backend format
    m_channels.resize(m_clipData.channelCount());
    qsizetype i = 0;
    for (const auto &frontendChannel : std::as_const(m_clipData))
        m_channels[i++].setFromQChannel(frontendChannel);
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 315, as _ZN13Qt3DAnimation9Animation13AnimationClip9clearDataEv
namespace Qt3DAnimation::Animation {
inline void AnimationClip::clearData()
{
    m_name.clear();
    m_channels.clear();
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 321, as _ZN13Qt3DAnimation9Animation13AnimationClip12findDurationEv
namespace Qt3DAnimation::Animation {
inline float AnimationClip::findDuration()
{
    // Iterate over the contained fcurves and find the longest one
    float tMax = 0.f;
    for (const Channel &channel : std::as_const(m_channels)) {
        for (const ChannelComponent &channelComponent : std::as_const(channel.channelComponents)) {
            const float t = channelComponent.fcurve.endTime();
            if (t > tMax)
                tMax = t;
        }
    }
    return tMax;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 335, as _ZN13Qt3DAnimation9Animation13AnimationClip25findChannelComponentCountEv
namespace Qt3DAnimation::Animation {
inline qsizetype AnimationClip::findChannelComponentCount()
{
    qsizetype channelCount = 0;
    for (const Channel &channel : std::as_const(m_channels))
        channelCount += channel.channelComponents.size();
    return channelCount;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 30, as local:gltfimporter.cpp:gltfTargetPropertyToChannelName
namespace Qt3DAnimation::Animation {
namespace {
inline QString gltfTargetPropertyToChannelName(const QString &propertyName)
{
    if (propertyName == QLatin1String("rotation"))
        return QLatin1String("Rotation");
    else if (propertyName == QLatin1String("translation"))
        return QLatin1String("Location");
    else if (propertyName == QLatin1String("scale"))
        return QLatin1String("Scale");

    qWarning() << "Unknown target property name";
    return QString();
}
}  // namespace
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 43, as local:gltfimporter.cpp:gltfToQKeyFrameInterpolation
namespace Qt3DAnimation::Animation {
namespace {
inline QKeyFrame::InterpolationType gltfToQKeyFrameInterpolation(GLTFImporter::Sampler::InterpolationMode mode)
{
    switch (mode) {
    case GLTFImporter::Sampler::Linear:
        return QKeyFrame::LinearInterpolation;
    case GLTFImporter::Sampler::Step:
        return QKeyFrame::ConstantInterpolation;
    case GLTFImporter::Sampler::CubicSpline:
        return QKeyFrame::BezierInterpolation;
    case GLTFImporter::Sampler::CatmullRomSpline:
        // TODO: Implement this interpolation type
        qWarning() << "Unhandled interpolation type";
        return QKeyFrame::LinearInterpolation;
    }

    return QKeyFrame::LinearInterpolation;
}
}  // namespace
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 61, as local:gltfimporter.cpp:jsonArrayToSqt
namespace Qt3DAnimation::Animation {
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
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 73, as local:gltfimporter.cpp:jsonArrayToVector3D
namespace Qt3DAnimation::Animation {
namespace {
inline void jsonArrayToVector3D(const QJsonArray &jsonArray, QVector3D &v)
{
    Q_ASSERT(jsonArray.size() == 3);
    v.setX(static_cast<float>(jsonArray.at(0).toDouble()));
    v.setY(static_cast<float>(jsonArray.at(1).toDouble()));
    v.setZ(static_cast<float>(jsonArray.at(2).toDouble()));
}
}  // namespace
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 81, as local:gltfimporter.cpp:jsonArrayToQuaternion
namespace Qt3DAnimation::Animation {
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
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 92, as local:gltfimporter.cpp:KEY_ACCESSORS
#define KEY_ACCESSORS               QLatin1String("accessors")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 93, as local:gltfimporter.cpp:KEY_ANIMATIONS
#define KEY_ANIMATIONS              QLatin1String("animations")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 94, as local:gltfimporter.cpp:KEY_ASSET
#define KEY_ASSET                   QLatin1String("asset")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 95, as local:gltfimporter.cpp:KEY_BUFFER
#define KEY_BUFFER                  QLatin1String("buffer")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 96, as local:gltfimporter.cpp:KEY_BUFFERS
#define KEY_BUFFERS                 QLatin1String("buffers")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 97, as local:gltfimporter.cpp:KEY_BUFFER_VIEW
#define KEY_BUFFER_VIEW             QLatin1String("bufferView")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 98, as local:gltfimporter.cpp:KEY_BUFFER_VIEWS
#define KEY_BUFFER_VIEWS            QLatin1String("bufferViews")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 99, as local:gltfimporter.cpp:KEY_BYTE_LENGTH
#define KEY_BYTE_LENGTH             QLatin1String("byteLength")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 100, as local:gltfimporter.cpp:KEY_BYTE_OFFSET
#define KEY_BYTE_OFFSET             QLatin1String("byteOffset")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 101, as local:gltfimporter.cpp:KEY_BYTE_STRIDE
#define KEY_BYTE_STRIDE             QLatin1String("byteStride")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 102, as local:gltfimporter.cpp:KEY_CAMERA
#define KEY_CAMERA                  QLatin1String("camera")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 103, as local:gltfimporter.cpp:KEY_CHANNELS
#define KEY_CHANNELS                QLatin1String("channels")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 104, as local:gltfimporter.cpp:KEY_CHILDREN
#define KEY_CHILDREN                QLatin1String("children")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 105, as local:gltfimporter.cpp:KEY_COMPONENT_TYPE
#define KEY_COMPONENT_TYPE          QLatin1String("componentType")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 106, as local:gltfimporter.cpp:KEY_COUNT
#define KEY_COUNT                   QLatin1String("count")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 107, as local:gltfimporter.cpp:KEY_JOINTS
#define KEY_JOINTS                  QLatin1String("joints")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 108, as local:gltfimporter.cpp:KEY_INPUT
#define KEY_INPUT                   QLatin1String("input")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 109, as local:gltfimporter.cpp:KEY_INTERPOLATION
#define KEY_INTERPOLATION           QLatin1String("interpolation")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 110, as local:gltfimporter.cpp:KEY_INVERSE_BIND_MATRICES
#define KEY_INVERSE_BIND_MATRICES   QLatin1String("inverseBindMatrices")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 111, as local:gltfimporter.cpp:KEY_MATRIX
#define KEY_MATRIX                  QLatin1String("matrix")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 112, as local:gltfimporter.cpp:KEY_MESH
#define KEY_MESH                    QLatin1String("mesh")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 113, as local:gltfimporter.cpp:KEY_NAME
#define KEY_NAME                    QLatin1String("name")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 114, as local:gltfimporter.cpp:KEY_NODE
#define KEY_NODE                    QLatin1String("node")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 115, as local:gltfimporter.cpp:KEY_NODES
#define KEY_NODES                   QLatin1String("nodes")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 116, as local:gltfimporter.cpp:KEY_OUTPUT
#define KEY_OUTPUT                  QLatin1String("output")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 117, as local:gltfimporter.cpp:KEY_PATH
#define KEY_PATH                    QLatin1String("path")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 118, as local:gltfimporter.cpp:KEY_ROTATION
#define KEY_ROTATION                QLatin1String("rotation")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 119, as local:gltfimporter.cpp:KEY_SAMPLER
#define KEY_SAMPLER                 QLatin1String("sampler")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 120, as local:gltfimporter.cpp:KEY_SAMPLERS
#define KEY_SAMPLERS                QLatin1String("samplers")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 121, as local:gltfimporter.cpp:KEY_SCALE
#define KEY_SCALE                   QLatin1String("scale")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 122, as local:gltfimporter.cpp:KEY_SKIN
#define KEY_SKIN                    QLatin1String("skin")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 123, as local:gltfimporter.cpp:KEY_SKINS
#define KEY_SKINS                   QLatin1String("skins")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 124, as local:gltfimporter.cpp:KEY_TARGET
#define KEY_TARGET                  QLatin1String("target")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 125, as local:gltfimporter.cpp:KEY_TRANSLATION
#define KEY_TRANSLATION             QLatin1String("translation")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 126, as local:gltfimporter.cpp:KEY_TYPE
#define KEY_TYPE                    QLatin1String("type")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 127, as local:gltfimporter.cpp:KEY_URI
#define KEY_URI                     QLatin1String("uri")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 128, as local:gltfimporter.cpp:KEY_VERSION
#define KEY_VERSION                 QLatin1String("version")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 405, as _ZN13Qt3DAnimation9Animation12GLTFImporter4loadEP9QIODevice
namespace Qt3DAnimation::Animation {
inline bool GLTFImporter::load(QIODevice *ioDev)
{
    if (Q_UNLIKELY(!setJSON(qLoadGLTF(ioDev->readAll())))) {
        qWarning("not a JSON document");
        return false;
    }

    auto file = qobject_cast<QFile*>(ioDev);
    if (file) {
        QFileInfo finfo(file->fileName());
        setBasePath(finfo.dir().absolutePath());
    }

    return parse();
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 401, as _ZN13Qt3DAnimation9Animation12GLTFImporterC1Ev
namespace Qt3DAnimation::Animation {
inline GLTFImporter::GLTFImporter()
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/fcurve.cpp, line 204, as _ZN13Qt3DAnimation9Animation7Channel4readERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline void Channel::read(const QJsonObject &json)
{
    name = json[QLatin1String("channelName")].toString();
    const auto jointIndexValue = json[QLatin1String("jointIndex")];
    if (!jointIndexValue.isUndefined())
        jointIndex = jointIndexValue.toInt();
    const QJsonArray channelComponentsArray = json[QLatin1String("channelComponents")].toArray();
    const qsizetype channelCount = channelComponentsArray.size();
    channelComponents.resize(channelCount);

    for (qsizetype i = 0; i < channelCount; ++i) {
        const QJsonObject channel = channelComponentsArray.at(i).toObject();
        channelComponents[i].read(channel);
    }
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 431, as _ZNK13Qt3DAnimation9Animation12GLTFImporter19createAnimationDataExRK7QString
namespace Qt3DAnimation::Animation {
inline GLTFImporter::AnimationNameAndChannels GLTFImporter::createAnimationData(qsizetype animationIndex, const QString &animationName) const
{
    AnimationNameAndChannels nameAndChannels;
    if (m_animations.isEmpty()) {
        qCWarning(Jobs) << "File does not contain any animation data";
        return nameAndChannels;
    }

    if (m_animations.size() == 1) {
        animationIndex = 0;
    } else if (animationIndex < 0 && !animationName.isEmpty()) {
        for (qsizetype i = 0; i < m_animations.size(); ++i) {
            if (m_animations[i].name == animationName) {
                animationIndex = i;
                break;
            }
        }
    }

    if (animationIndex < 0 || animationIndex >= m_animations.size()) {
        qCWarning(Jobs) << "Invalid animation index. Skipping.";
        return nameAndChannels;
    }
    const Animation &animation = m_animations[animationIndex];
    nameAndChannels.name = animation.name;

    // Create node index to joint index lookup tables for each skin
    QList<QHash<qsizetype, qsizetype>> nodeIndexToJointIndexMaps;
    nodeIndexToJointIndexMaps.reserve(m_skins.size());
    for (const auto &skin : m_skins)
        nodeIndexToJointIndexMaps.push_back(createNodeIndexToJointIndexMap(skin));

    for (const auto &channel : animation.channels) {
        Qt3DAnimation::Animation::Channel outputChannel;
        outputChannel.name = gltfTargetPropertyToChannelName(channel.targetProperty);

        // Find the node index to joint index map that contains the target node and
        // look up the joint index from it. If no such map is found, the target joint
        // is not part of a skeleton and so we can just set the jointIndex to -1.
        qsizetype jointIndex = -1;
        for (const auto &map : nodeIndexToJointIndexMaps) {
            const auto result = map.find(channel.targetNodeIndex);
            if (result != map.cend()) {
                jointIndex = result.value();
                break;
            }
        }
        outputChannel.jointIndex = jointIndex;

        const auto &sampler = animation.samplers[channel.samplerIndex];
        const auto interpolationType = gltfToQKeyFrameInterpolation(sampler.interpolationMode);

        if (sampler.inputAccessorIndex == -1 || sampler.outputAccessorIndex == -1) {
            qWarning() << "Skipping channel due to invalid accessor indices in the sampler" << Qt::endl;
            continue;
        }

        const auto &inputAccessor = m_accessors[sampler.inputAccessorIndex];
        const auto &outputAccessor = m_accessors[sampler.outputAccessorIndex];

        if (inputAccessor.type != Qt3DCore::QAttribute::Float) {
            qWarning() << "Input accessor has wrong data type. Skipping channel.";
            continue;
        }

        if (outputAccessor.type != Qt3DCore::QAttribute::Float) {
            qWarning() << "Output accessor has wrong data type. Skipping channel.";
            continue;
        }

        if (inputAccessor.count != outputAccessor.count) {
            qWarning() << "Warning!!! Input accessor has" << inputAccessor.count
                       << "entries and output accessor has" << outputAccessor.count
                       << "entries. They should match. Please check your data.";
            continue;
        }

        // TODO: Allow Qt 3D animation data to share timestamps between multiple
        // channel components. I.e. allow key frame values of composite types.
        // Doesn't give as much freedom but more efficient at runtime.

        // Get the key frame times first as these are common to all components of the
        // key frame values.
        const int keyFrameCount = inputAccessor.count;
        QVector<float> keyframeTimes(keyFrameCount);
        for (int i = 0; i < keyFrameCount; ++i) {
            const auto rawTimestamp = accessorData(sampler.inputAccessorIndex, i);
            keyframeTimes[i] = *reinterpret_cast<const float*>(rawTimestamp.data);
        }

        // Create a ChannelComponent for each component of the output sampler and
        // populate it with data.
        switch (outputAccessor.dataSize) {
        // TODO: Handle other types as needed
        case 3: {
            // vec3
            const int componentCount = 3;

            // Construct the channel component names and add component to the channel
            const QStringList suffixes
                    = (QStringList() << QLatin1String("X") << QLatin1String("Y") << QLatin1String("Z"));
            outputChannel.channelComponents.resize(componentCount);
            for (int componentIndex = 0; componentIndex < componentCount; ++componentIndex) {
                outputChannel.channelComponents[componentIndex].name
                        = QString(QLatin1String("%1 %2")).arg(outputChannel.name,
                                                              suffixes[componentIndex]);
            }

            // Populate the fcurves in the channel components
            for (int i = 0; i < keyFrameCount; ++i) {
                const auto rawKeyframeValue = accessorData(sampler.outputAccessorIndex, i);
                QVector3D v;
                memcpy(&v, rawKeyframeValue.data, rawKeyframeValue.byteLength);

                for (int componentIndex = 0; componentIndex < componentCount; ++componentIndex) {
                    Keyframe keyFrame;
                    keyFrame.interpolation = interpolationType;
                    keyFrame.value = v[componentIndex];
                    outputChannel.channelComponents[componentIndex].fcurve.appendKeyframe(keyframeTimes[i], keyFrame);
                }
            }

            break;
        } // case 3

        case 4: {
            // vec4 or quaternion
            const int componentCount = 4;

            // Construct the channel component names and add component to the channel
            const QStringList rotationSuffixes = (QStringList()
                << QLatin1String("X") << QLatin1String("Y") << QLatin1String("Z") << QLatin1String("W"));
            const QStringList standardSuffixes = (QStringList()
                << QLatin1String("X") << QLatin1String("Y") << QLatin1String("Z"));
            const QStringList suffixes = (channel.targetProperty == QLatin1String("rotation"))
                   ? rotationSuffixes : standardSuffixes;
            outputChannel.channelComponents.resize(componentCount);
            for (int componentIndex = 0; componentIndex < componentCount; ++componentIndex) {
                outputChannel.channelComponents[componentIndex].name
                        = QString(QLatin1String("%1 %2")).arg(outputChannel.name,
                                                              suffixes[componentIndex]);
            }

            // Populate the fcurves in the channel components
            for (int i = 0; i < keyFrameCount; ++i) {
                const auto rawKeyframeValue = accessorData(sampler.outputAccessorIndex, i);
                QVector4D v;
                memcpy(&v, rawKeyframeValue.data, rawKeyframeValue.byteLength);

                for (int componentIndex = 0; componentIndex < componentCount; ++componentIndex) {
                    Keyframe keyFrame;
                    keyFrame.interpolation = interpolationType;
                    keyFrame.value = v[componentIndex];
                    outputChannel.channelComponents[componentIndex].fcurve.appendKeyframe(keyframeTimes[i], keyFrame);
                }
            }

            break;
        } // case 4
        }

        nameAndChannels.channels.push_back(outputChannel);
    }

    return nameAndChannels;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 623, as _ZN13Qt3DAnimation9Animation12GLTFImporter11setBasePathERK7QString
namespace Qt3DAnimation::Animation {
inline void GLTFImporter::setBasePath(const QString &path)
{
    m_basePath = path;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 637, as _ZN13Qt3DAnimation9Animation12GLTFImporter5parseEv
namespace Qt3DAnimation::Animation {
inline bool GLTFImporter::parse()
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
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 628, as _ZN13Qt3DAnimation9Animation12GLTFImporter7setJSONERK13QJsonDocument
namespace Qt3DAnimation::Animation {
inline bool GLTFImporter::setJSON(const QJsonDocument &json)
{
    if (!json.isObject())
        return false;
    m_json = json;
    cleanup();
    return true;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/fcurve.cpp, line 192, as _ZN13Qt3DAnimation9Animation16ChannelComponent4readERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline void ChannelComponent::read(const QJsonObject &json)
{
    name = json[QLatin1String("channelComponentName")].toString();
    fcurve.read(json);
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 598, as _ZNK13Qt3DAnimation9Animation12GLTFImporter12accessorDataEii
namespace Qt3DAnimation::Animation {
inline GLTFImporter::RawData GLTFImporter::accessorData(int accessorIndex, int index) const
{
    const AccessorData &accessor = m_accessors[accessorIndex];
    const BufferView &bufferView = m_bufferViews[accessor.bufferViewIndex];
    const BufferData &bufferData = m_bufferDatas[bufferView.bufferIndex];
    const QByteArray &ba = bufferData.data;
    const char *rawData = ba.constData() + bufferView.byteOffset + accessor.byteOffset;

    const uint typeSize = accessorTypeSize(accessor.type);
    const qsizetype stride = (accessor.byteStride == 0)
            ? accessor.dataSize * typeSize
            : accessor.byteStride;

    const char* data = rawData + index * stride;
    if (data - rawData > ba.size()) {
        qWarning("Attempting to access data beyond end of buffer");
        return RawData{ nullptr, 0 };
    }

    const quint64 byteLength = accessor.dataSize * typeSize;
    RawData rd{ data, byteLength };

    return rd;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 421, as _ZNK13Qt3DAnimation9Animation12GLTFImporter30createNodeIndexToJointIndexMapERKNS1_4SkinE
namespace Qt3DAnimation::Animation {
inline QHash<qsizetype, qsizetype> GLTFImporter::createNodeIndexToJointIndexMap(const Skin &skin) const
{
    const qsizetype jointCount = skin.jointNodeIndices.size();
    QHash<qsizetype, qsizetype> nodeIndexToJointIndexMap;
    nodeIndexToJointIndexMap.reserve(jointCount);
    for (qsizetype i = 0; i < jointCount; ++i)
        nodeIndexToJointIndexMap.insert(skin.jointNodeIndices[i], i);
    return nodeIndexToJointIndexMap;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 653, as _ZN13Qt3DAnimation9Animation12GLTFImporter10parseGLTF2Ev
namespace Qt3DAnimation::Animation {
inline bool GLTFImporter::parseGLTF2()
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

    const QJsonArray animations = m_json.object().value(KEY_ANIMATIONS).toArray();
    for (const auto animationValue : animations)
        success &= processJSONAnimation(animationValue.toObject());

    const QJsonArray nodes = m_json.object().value(KEY_NODES).toArray();
    for (const auto nodeValue : nodes)
        success &= processJSONNode(nodeValue.toObject());
    setupNodeParentLinks();

    // TODO: Make a complete GLTF 2 parser by extending to other top level elements:
    // scenes, animations, meshes etc.

    return success;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 359, as _ZN13Qt3DAnimation9Animation12GLTFImporter16accessorTypeSizeEN8Qt3DCore10QAttribute14VertexBaseTypeE
namespace Qt3DAnimation::Animation {
inline uint GLTFImporter::accessorTypeSize(Qt3DCore::QAttribute::VertexBaseType componentType)
{
    switch (componentType) {
    case Qt3DCore::QAttribute::Byte:
    case Qt3DCore::QAttribute::UnsignedByte:
         return 1;

    case Qt3DCore::QAttribute::Short:
    case Qt3DCore::QAttribute::UnsignedShort:
        return 2;

    case Qt3DCore::QAttribute::Int:
    case Qt3DCore::QAttribute::Float:
        return 4;

    default:
        qWarning("Unhandled accessor data type %d", componentType);
        return 0;
    }
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 687, as _ZN13Qt3DAnimation9Animation12GLTFImporter7cleanupEv
namespace Qt3DAnimation::Animation {
inline void GLTFImporter::cleanup()
{
    m_accessors.clear();
    m_bufferViews.clear();
    m_bufferDatas.clear();
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/fcurve.cpp, line 134, as _ZN13Qt3DAnimation9Animation6FCurve4readERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline void FCurve::read(const QJsonObject &json)
{
    clearKeyframes();

    const QJsonArray keyframeArray = json[QLatin1String("keyFrames")].toArray();
    const qsizetype keyframeCount = keyframeArray.size();

    for (int i = 0; i < keyframeCount; ++i) {
        const QJsonObject keyframeData = keyframeArray.at(i).toObject();

        // Extract the keyframe local time and value
        const QJsonArray keyframeCoords = keyframeData[QLatin1String("coords")].toArray();
        float localTime = keyframeCoords.at(0).toDouble();

        Keyframe keyframe;
        keyframe.value = keyframeCoords.at(1).toDouble();

        if (keyframeData.contains(QLatin1String("leftHandle"))) {
            keyframe.interpolation = QKeyFrame::BezierInterpolation;

            const QJsonArray leftHandle = keyframeData[QLatin1String("leftHandle")].toArray();
            keyframe.leftControlPoint[0] = leftHandle.at(0).toDouble();
            keyframe.leftControlPoint[1] = leftHandle.at(1).toDouble();

            const QJsonArray rightHandle = keyframeData[QLatin1String("rightHandle")].toArray();
            keyframe.rightControlPoint[0] = rightHandle.at(0).toDouble();
            keyframe.rightControlPoint[1] = rightHandle.at(1).toDouble();
        } else {
            keyframe.interpolation = QKeyFrame::LinearInterpolation;
        }

        appendKeyframe(localTime, keyframe);
    }

    // TODO: Ensure beziers have no loops or cusps by scaling the control points
    // back so they do not interset.
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 780, as _ZN13Qt3DAnimation9Animation12GLTFImporter15processJSONNodeERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline bool GLTFImporter::processJSONNode(const QJsonObject &json)
{
    Node node(json);

    // TODO: Perform sanity checks

    m_nodes.push_back(node);
    return true;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 742, as _ZN13Qt3DAnimation9Animation12GLTFImporter15processJSONSkinERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline bool GLTFImporter::processJSONSkin(const QJsonObject &json)
{
    Skin skin(json);

    // TODO: Perform sanity checks

    m_skins.push_back(skin);
    return true;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 694, as _ZN13Qt3DAnimation9Animation12GLTFImporter17processJSONBufferERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline bool GLTFImporter::processJSONBuffer(const QJsonObject &json)
{
    // Store buffer details and load data into memory
    BufferData buffer(json);
    buffer.data = resolveLocalData(buffer.path);
    if (buffer.data.isEmpty())
        return false;

    m_bufferDatas.push_back(buffer);
    return true;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 732, as _ZN13Qt3DAnimation9Animation12GLTFImporter19processJSONAccessorERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline bool GLTFImporter::processJSONAccessor(const QJsonObject &json)
{
    AccessorData accessor(json);

    // TODO: Perform sanity checks

    m_accessors.push_back(accessor);
    return true;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 752, as _ZN13Qt3DAnimation9Animation12GLTFImporter20processJSONAnimationERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline bool GLTFImporter::processJSONAnimation(const QJsonObject &json)
{
    const Animation animation(json);

    for (const auto &channel : animation.channels) {
        if (channel.samplerIndex == -1)
            qWarning() << "Invalid sampler index in animation"
                       << animation.name << "for channel targeting node"
                       << channel.targetNodeIndex << " and property"
                       << channel.targetProperty;
    }

    for (const auto &sampler : animation.samplers) {
        if (sampler.inputAccessorIndex == -1) {
            qWarning() << "Sampler for animaton" << animation.name
                       << "references has an invalid input accessor index";
        }

        if (sampler.outputAccessorIndex == -1) {
            qWarning() << "Sampler for animaton" << animation.name
                       << "references has an invalid output accessor index";
        }
    }

    m_animations.push_back(animation);
    return true;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 790, as _ZN13Qt3DAnimation9Animation12GLTFImporter20setupNodeParentLinksEv
namespace Qt3DAnimation::Animation {
inline void GLTFImporter::setupNodeParentLinks()
{
    const qsizetype nodeCount = m_nodes.size();
    for (qsizetype i = 0; i < nodeCount; ++i) {
        const Node &node = m_nodes[i];
        const QList<qsizetype> &childNodeIndices = node.childNodeIndices;
        for (const auto childNodeIndex : childNodeIndices) {
            Q_ASSERT(childNodeIndex < m_nodes.size());
            Node &childNode = m_nodes[childNodeIndex];
            Q_ASSERT(childNode.parentNodeIndex == -1);
            childNode.parentNodeIndex = i;
        }
    }
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 706, as _ZN13Qt3DAnimation9Animation12GLTFImporter21processJSONBufferViewERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline bool GLTFImporter::processJSONBufferView(const QJsonObject &json)
{
    BufferView bufferView(json);

    // Perform sanity checks
    const auto bufferIndex = bufferView.bufferIndex;
    if (Q_UNLIKELY(bufferIndex) >= m_bufferDatas.size()) {
        qWarning("Unknown buffer %d when processing buffer view", bufferIndex);
        return false;
    }

    const auto &bufferData = m_bufferDatas[bufferIndex];
    if (bufferView.byteOffset > bufferData.byteLength) {
        qWarning("Bufferview has offset greater than buffer %d length", bufferIndex);
        return false;
    }

    if (Q_UNLIKELY(bufferView.byteOffset + bufferView.byteLength > bufferData.byteLength)) {
        qWarning("BufferView extends beyond end of buffer %d", bufferIndex);
        return false;
    }

    m_bufferViews.push_back(bufferView);
    return true;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 136, as _ZN13Qt3DAnimation9Animation12GLTFImporter10BufferDataC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::BufferData::BufferData(const QJsonObject &json)
    : byteLength(json.value(KEY_BYTE_LENGTH).toInt())
    , path(json.value(KEY_URI).toString())
    , data()
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 151, as _ZN13Qt3DAnimation9Animation12GLTFImporter10BufferViewC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::BufferView::BufferView(const QJsonObject &json)
    : byteOffset(json.value(KEY_BYTE_OFFSET).toInt())
    , byteLength(json.value(KEY_BYTE_LENGTH).toInt())
    , bufferIndex(json.value(KEY_BUFFER).toInt())
    , target(0)
{
    const auto targetValue = json.value(KEY_TARGET);
    if (!targetValue.isUndefined())
        target = targetValue.toInt();
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 171, as _ZN13Qt3DAnimation9Animation12GLTFImporter12AccessorDataC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::AccessorData::AccessorData(const QJsonObject &json)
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
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 291, as _ZN13Qt3DAnimation9Animation12GLTFImporter4NodeC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Node::Node(const QJsonObject &json)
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
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 193, as _ZN13Qt3DAnimation9Animation12GLTFImporter4SkinC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Skin::Skin(const QJsonObject &json)
    : name(json.value(KEY_NAME).toString())
    , inverseBindAccessorIndex(json.value(KEY_INVERSE_BIND_MATRICES).toInt())
{
    QJsonArray jointNodes = json.value(KEY_JOINTS).toArray();
    jointNodeIndices.reserve(jointNodes.size());
    for (const auto jointNodeValue : jointNodes)
        jointNodeIndices.push_back(jointNodeValue.toInt());
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 262, as _ZN13Qt3DAnimation9Animation12GLTFImporter9AnimationC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Animation::Animation(const QJsonObject &json)
    : name(json.value(KEY_NAME).toString())
{
    QJsonArray channelsArray = json.value(KEY_CHANNELS).toArray();
    channels.reserve(channelsArray.size());
    for (const auto channelValue : channelsArray) {
        Channel channel(channelValue.toObject());
        channels.push_back(channel);
    }

    QJsonArray samplersArray = json.value(KEY_SAMPLERS).toArray();
    samplers.reserve(samplersArray.size());
    for (const auto samplerValue : samplersArray) {
        Sampler sampler(samplerValue.toObject());
        samplers.push_back(sampler);
    }
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 805, as _ZNK13Qt3DAnimation9Animation12GLTFImporter16resolveLocalDataERK7QString
namespace Qt3DAnimation::Animation {
inline QByteArray GLTFImporter::resolveLocalData(const QString &path) const
{
    QDir d(m_basePath);
    Q_ASSERT(d.exists());

    QString absPath = d.absoluteFilePath(path);
    QFile f(absPath);
    if (!f.open(QIODevice::ReadOnly))
        return QByteArray();
    return f.readAll();
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 339, as _ZN13Qt3DAnimation9Animation12GLTFImporter20accessorTypeFromJSONEi
namespace Qt3DAnimation::Animation {
inline Qt3DCore::QAttribute::VertexBaseType GLTFImporter::accessorTypeFromJSON(int componentType)
{
    if (componentType == GL_BYTE)
        return Qt3DCore::QAttribute::Byte;
    else if (componentType == GL_UNSIGNED_BYTE)
        return Qt3DCore::QAttribute::UnsignedByte;
    else if (componentType == GL_SHORT)
        return Qt3DCore::QAttribute::Short;
    else if (componentType == GL_UNSIGNED_SHORT)
        return Qt3DCore::QAttribute::UnsignedShort;
    else if (componentType == GL_UNSIGNED_INT)
        return Qt3DCore::QAttribute::UnsignedInt;
    else if (componentType == GL_FLOAT)
        return Qt3DCore::QAttribute::Float;

    // There shouldn't be an invalid case here
    qWarning("unsupported accessor type %d", componentType);
    return Qt3DCore::QAttribute::Float;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 380, as _ZN13Qt3DAnimation9Animation12GLTFImporter24accessorDataSizeFromJsonERK7QString
namespace Qt3DAnimation::Animation {
inline uint GLTFImporter::accessorDataSizeFromJson(const QString &type)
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
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 210, as _ZN13Qt3DAnimation9Animation12GLTFImporter7ChannelC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Channel::Channel(const QJsonObject &json)
    : samplerIndex(json.value(KEY_SAMPLER).toInt())
    , targetNodeIndex(-1)
    , targetProperty()
{
    const auto targetJson = json.value(KEY_TARGET).toObject();
    targetNodeIndex = targetJson.value(KEY_NODE).toInt();
    targetProperty = targetJson.value(KEY_PATH).toString();
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 227, as _ZN13Qt3DAnimation9Animation12GLTFImporter7SamplerC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Sampler::Sampler(const QJsonObject &json)
    : inputAccessorIndex(json.value(KEY_INPUT).toInt())
    , outputAccessorIndex(json.value(KEY_OUTPUT).toInt())
    , interpolationMode(Linear)
{
    const auto interpolation = json.value(KEY_INTERPOLATION).toString();
    if (interpolation == QLatin1String("LINEAR"))
        interpolationMode = Linear;
    else if (interpolation == QLatin1String("STEP"))
        interpolationMode = Step;
    else if (interpolation == QLatin1String("CATMULLROMSPLINE"))
        interpolationMode = CatmullRomSpline;
    else if (interpolation == QLatin1String("CUBICSPLINE"))
        interpolationMode = CubicSpline;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 100, as _ZN13Qt3DAnimation9Animation13AnimationClip13loadAnimationEv
namespace Qt3DAnimation::Animation {
inline void AnimationClip::loadAnimation()
{
    qCDebug(Jobs) << Q_FUNC_INFO << m_source;
    clearData();

    // Load the data
    switch (m_dataType) {
    case File:
        loadAnimationFromUrl();
        break;

    case Data:
        loadAnimationFromData();
        break;

    default:
        Q_UNREACHABLE();
    }

    // Update the duration
    const float t = findDuration();
    setDuration(t);

    m_channelComponentCount = findChannelComponentCount();

    // If using a loader inform the frontend of the status change
    if (m_source.isEmpty()) {
        if (qFuzzyIsNull(t) || m_channelComponentCount == 0)
            setStatus(QAnimationClipLoader::Error);
        else
            setStatus(QAnimationClipLoader::Ready);
    }

    // notify all ClipAnimators and BlendedClipAnimators that depend on this clip,
    // that the clip has changed and that they are now dirty
    {
        QMutexLocker lock(&m_mutex);
        for (const Qt3DCore::QNodeId &id : std::as_const(m_dependingAnimators)) {
            ClipAnimator *animator = m_handler->clipAnimatorManager()->lookupResource(id);
            if (animator)
                animator->animationClipMarkedDirty();
        }
        for (const Qt3DCore::QNodeId &id : std::as_const(m_dependingBlendedAnimators)) {
            BlendedClipAnimator *animator = m_handler->blendedClipAnimatorManager()->lookupResource(id);
            if (animator)
                animator->animationClipMarkedDirty();
        }
        m_dependingAnimators.clear();
        m_dependingBlendedAnimators.clear();
    }

    qCDebug(Jobs) << "Loaded animation data:" << *this;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/animationclip.cpp, line 154, as _ZN13Qt3DAnimation9Animation13AnimationClip20loadAnimationFromUrlEv
namespace Qt3DAnimation::Animation {
inline void AnimationClip::loadAnimationFromUrl()
{
    // TODO: Handle remote files
    QString filePath = Qt3DCore::QUrlHelper::urlToLocalFileOrQrc(m_source);
    QFile file(filePath);
    if (!file.open(QIODevice::ReadOnly)) {
        qWarning() << "Could not find animation clip:" << filePath;
        setStatus(QAnimationClipLoader::Error);
        return;
    }

    // Extract the animationName or animationIndex from the url query parameters.
    // If both present, animationIndex wins.
    int animationIndex = -1;
    QString animationName;
    if (m_source.hasQuery()) {
        QUrlQuery query(m_source);
        if (query.hasQueryItem(ANIMATION_INDEX_KEY)) {
            bool ok = false;
            int i = query.queryItemValue(ANIMATION_INDEX_KEY).toInt(&ok);
            if (ok)
                animationIndex = i;
        }

        if (animationIndex == -1 && query.hasQueryItem(ANIMATION_NAME_KEY)) {
            animationName = query.queryItemValue(ANIMATION_NAME_KEY);
        }

        qCDebug(Jobs) << "animationIndex =" << animationIndex;
        qCDebug(Jobs) << "animationName =" << animationName;
    }

    // TODO: Convert to plugins
    // Load glTF or "native"
    if (filePath.endsWith(QLatin1String("gltf"))) {
        qCDebug(Jobs) << "Loading glTF animation from" << filePath;
        GLTFImporter gltf;
        gltf.load(&file);
        auto nameAndChannels = gltf.createAnimationData(animationIndex, animationName);
        m_name = nameAndChannels.name;
        m_channels = nameAndChannels.channels;
    } else if (filePath.endsWith(QLatin1String("json"))) {
        // Native format
        QByteArray animationData = file.readAll();
        QJsonDocument document = QJsonDocument::fromJson(animationData);
        QJsonObject rootObject = document.object();

        // TODO: Allow loading of a named animation from a file containing many
        const QJsonArray animationsArray = rootObject[QLatin1String("animations")].toArray();
        qCDebug(Jobs) << "Found" << animationsArray.size() << "animations:";
        for (qsizetype i = 0; i < animationsArray.size(); ++i) {
            QJsonObject animation = animationsArray.at(i).toObject();
            qCDebug(Jobs) << "Animation Name:" << animation[QLatin1String("animationName")].toString();
        }

        // Find which animation clip to load from the file.
        // Give priority to animationIndex over animationName
        if (animationIndex >= animationsArray.size()) {
            qCWarning(Jobs) << "Invalid animation index. Skipping.";
            return;
        }

        if (animationsArray.size() == 1) {
            animationIndex = 0;
        } else if (animationIndex < 0 && !animationName.isEmpty()) {
            // Can we find an animation of the correct name?
            bool foundAnimation = false;
            for (qsizetype i = 0; i < animationsArray.size(); ++i) {
                if (animationsArray.at(i)[ANIMATION_NAME_KEY].toString() == animationName) {
                    animationIndex = i;
                    foundAnimation = true;
                    break;
                }
            }

            if (!foundAnimation) {
                qCWarning(Jobs) << "Invalid animation name. Skipping.";
                return;
            }
        }

        if (animationIndex < 0 || animationIndex >= animationsArray.size()) {
            qCWarning(Jobs) << "Failed to find animation. Skipping.";
            return;
        }

        QJsonObject animation = animationsArray.at(animationIndex).toObject();
        m_name = animation[QLatin1String("animationName")].toString();

        QJsonArray channelsArray = animation[QLatin1String("channels")].toArray();
        const qsizetype channelCount = channelsArray.size();
        m_channels.resize(channelCount);
        for (qsizetype i = 0; i < channelCount; ++i) {
            const QJsonObject group = channelsArray.at(i).toObject();
            m_channels[i].read(group);
        }
    } else {
        qWarning() << "Unknown animation clip type. Please use json or glTF 2.0";
        setStatus(QAnimationClipLoader::Error);
    }
}
}  // namespace Qt3DAnimation::Animation
//  -----------------------------------------------------------------------

//  Qt3DAnimation::Animation::AnimationClip::AnimationClip()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::AnimationClip *ritual_ZN13Qt3DAnimation9Animation13AnimationClipC1Ev() {
  return new Qt3DAnimation::Animation::AnimationClip();
}

//  void Qt3DAnimation::Animation::AnimationClip::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13AnimationClip7cleanupEv(
    Qt3DAnimation::Animation::AnimationClip *self) {
  self->cleanup();
}

//  void Qt3DAnimation::Animation::AnimationClip::setSource(const QUrl
//      &source)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13AnimationClip9setSourceERK4QUrl(
    Qt3DAnimation::Animation::AnimationClip *self,
    const QUrl *source) {
  self->setSource(*source);
}

//  QUrl Qt3DAnimation::Animation::AnimationClip::source() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK13Qt3DAnimation9Animation13AnimationClip6sourceEv(
    const Qt3DAnimation::Animation::AnimationClip *self) {
  return new QUrl(self->source());
}

//  void Qt3DAnimation::Animation::AnimationClip::setStatus(QAnimationClipLoa
//      der::Status status)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13AnimationClip9setStatusENS_20QAnimationClipLoader6StatusE(
    Qt3DAnimation::Animation::AnimationClip *self,
    Qt3DAnimation::QAnimationClipLoader::Status status) {
  self->setStatus(status);
}

//  QAnimationClipLoader::Status
//      Qt3DAnimation::Animation::AnimationClip::status() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipLoader::Status ritual_ZNK13Qt3DAnimation9Animation13AnimationClip6statusEv(
    const Qt3DAnimation::Animation::AnimationClip *self) {
  return self->status();
}

//  void Qt3DAnimation::Animation::AnimationClip::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13AnimationClip16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DAnimation::Animation::AnimationClip *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  void
//      Qt3DAnimation::Animation::AnimationClip::addDependingClipAnimator(con
//      st Qt3DCore::QNodeId &id)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13AnimationClip24addDependingClipAnimatorERKN8Qt3DCore7QNodeIdE(
    Qt3DAnimation::Animation::AnimationClip *self,
    const Qt3DCore::QNodeId *id) {
  self->addDependingClipAnimator(*id);
}

//  void Qt3DAnimation::Animation::AnimationClip::addDependingBlendedClipAnim
//      ator(const Qt3DCore::QNodeId &id)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13AnimationClip31addDependingBlendedClipAnimatorERKN8Qt3DCore7QNodeIdE(
    Qt3DAnimation::Animation::AnimationClip *self,
    const Qt3DCore::QNodeId *id) {
  self->addDependingBlendedClipAnimator(*id);
}

//  QString Qt3DAnimation::Animation::AnimationClip::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13Qt3DAnimation9Animation13AnimationClip4nameEv(
    const Qt3DAnimation::Animation::AnimationClip *self) {
  return new QString(self->name());
}

//  const QVector<Channel>
//      &Qt3DAnimation::Animation::AnimationClip::channels() const
extern "C" Q_DECL_EXPORT
const QVector<Qt3DAnimation::Animation::Channel> *ritual_ZNK13Qt3DAnimation9Animation13AnimationClip8channelsEv(
    const Qt3DAnimation::Animation::AnimationClip *self) {
  return &(self->channels());
}

//  void Qt3DAnimation::Animation::AnimationClip::setDuration(float duration)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13AnimationClip11setDurationEf(
    Qt3DAnimation::Animation::AnimationClip *self,
    float duration) {
  self->setDuration(duration);
}

//  float Qt3DAnimation::Animation::AnimationClip::duration() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13Qt3DAnimation9Animation13AnimationClip8durationEv(
    const Qt3DAnimation::Animation::AnimationClip *self) {
  return self->duration();
}

//  qsizetype Qt3DAnimation::Animation::AnimationClip::channelIndex(const
//      QString &channelName, qsizetype jointIndex) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK13Qt3DAnimation9Animation13AnimationClip12channelIndexERK7QStringx(
    const Qt3DAnimation::Animation::AnimationClip *self,
    const QString *channelName,
    qsizetype jointIndex) {
  return self->channelIndex(*channelName, jointIndex);
}

//  qsizetype Qt3DAnimation::Animation::AnimationClip::channelCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK13Qt3DAnimation9Animation13AnimationClip12channelCountEv(
    const Qt3DAnimation::Animation::AnimationClip *self) {
  return self->channelCount();
}

//  qsizetype Qt3DAnimation::Animation::AnimationClip::channelComponentBaseIn
//      dex(qsizetype channelGroupIndex) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK13Qt3DAnimation9Animation13AnimationClip25channelComponentBaseIndexEx(
    const Qt3DAnimation::Animation::AnimationClip *self,
    qsizetype channelGroupIndex) {
  return self->channelComponentBaseIndex(channelGroupIndex);
}

//  void Qt3DAnimation::Animation::AnimationClip::loadAnimationFromData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13AnimationClip21loadAnimationFromDataEv(
    Qt3DAnimation::Animation::AnimationClip *self) {
  self->loadAnimationFromData();
}

//  void Qt3DAnimation::Animation::AnimationClip::clearData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13AnimationClip9clearDataEv(
    Qt3DAnimation::Animation::AnimationClip *self) {
  self->clearData();
}

//  float Qt3DAnimation::Animation::AnimationClip::findDuration()
extern "C" Q_DECL_EXPORT
float ritual_ZN13Qt3DAnimation9Animation13AnimationClip12findDurationEv(
    Qt3DAnimation::Animation::AnimationClip *self) {
  return self->findDuration();
}

//  qsizetype
//      Qt3DAnimation::Animation::AnimationClip::findChannelComponentCount()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN13Qt3DAnimation9Animation13AnimationClip25findChannelComponentCountEv(
    Qt3DAnimation::Animation::AnimationClip *self) {
  return self->findChannelComponentCount();
}

//  void Qt3DAnimation::Animation::AnimationClip::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13Qt3DAnimation9Animation13AnimationClip16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DAnimation::Animation::AnimationClip *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DAnimation::Animation::AnimationClip::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DAnimation/qanimationclipdata.h>
#include <Qt3DAnimation/private/fcurve_p.h>
#include <QtCore/qlist.h>

//  reads the data member QUrl
//      Qt3DAnimation::Animation::AnimationClip::m_source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_13Qt3DAnimation9Animation13AnimationClip8m_source(
    Qt3DAnimation::Animation::AnimationClip *self) {
  return &self->m_source;
}

//  writes the data member QUrl
//      Qt3DAnimation::Animation::AnimationClip::m_source
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation13AnimationClip8m_source(
    Qt3DAnimation::Animation::AnimationClip *self,
    const QUrl *value) {
  self->m_source = *value;
}

//  reads the data member QAnimationClipLoader::Status
//      Qt3DAnimation::Animation::AnimationClip::m_status
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipLoader::Status ritual_get_13Qt3DAnimation9Animation13AnimationClip8m_status(
    Qt3DAnimation::Animation::AnimationClip *self) {
  return self->m_status;
}

//  writes the data member QAnimationClipLoader::Status
//      Qt3DAnimation::Animation::AnimationClip::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation13AnimationClip8m_status(
    Qt3DAnimation::Animation::AnimationClip *self,
    Qt3DAnimation::QAnimationClipLoader::Status value) {
  self->m_status = value;
}

//  reads the data member QAnimationClipData
//      Qt3DAnimation::Animation::AnimationClip::m_clipData
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipData *ritual_get_13Qt3DAnimation9Animation13AnimationClip10m_clipData(
    Qt3DAnimation::Animation::AnimationClip *self) {
  return &self->m_clipData;
}

//  writes the data member QAnimationClipData
//      Qt3DAnimation::Animation::AnimationClip::m_clipData
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation13AnimationClip10m_clipData(
    Qt3DAnimation::Animation::AnimationClip *self,
    const Qt3DAnimation::QAnimationClipData *value) {
  self->m_clipData = *value;
}

//  reads the data member ClipDataType
//      Qt3DAnimation::Animation::AnimationClip::m_dataType
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::AnimationClip::ClipDataType ritual_get_13Qt3DAnimation9Animation13AnimationClip10m_dataType(
    Qt3DAnimation::Animation::AnimationClip *self) {
  return self->m_dataType;
}

//  writes the data member ClipDataType
//      Qt3DAnimation::Animation::AnimationClip::m_dataType
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation13AnimationClip10m_dataType(
    Qt3DAnimation::Animation::AnimationClip *self,
    Qt3DAnimation::Animation::AnimationClip::ClipDataType value) {
  self->m_dataType = value;
}

//  reads the data member QString
//      Qt3DAnimation::Animation::AnimationClip::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation9Animation13AnimationClip6m_name(
    Qt3DAnimation::Animation::AnimationClip *self) {
  return new QString(self->m_name);
}

//  writes the data member QString
//      Qt3DAnimation::Animation::AnimationClip::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation13AnimationClip6m_name(
    Qt3DAnimation::Animation::AnimationClip *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QVector<Channel>
//      Qt3DAnimation::Animation::AnimationClip::m_channels
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::Channel> *ritual_get_13Qt3DAnimation9Animation13AnimationClip10m_channels(
    Qt3DAnimation::Animation::AnimationClip *self) {
  return &self->m_channels;
}

//  writes the data member QVector<Channel>
//      Qt3DAnimation::Animation::AnimationClip::m_channels
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation13AnimationClip10m_channels(
    Qt3DAnimation::Animation::AnimationClip *self,
    const QList<Qt3DAnimation::Animation::Channel> *value) {
  self->m_channels = *value;
}

//  reads the data member float
//      Qt3DAnimation::Animation::AnimationClip::m_duration
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation9Animation13AnimationClip10m_duration(
    Qt3DAnimation::Animation::AnimationClip *self) {
  return self->m_duration;
}

//  writes the data member float
//      Qt3DAnimation::Animation::AnimationClip::m_duration
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation13AnimationClip10m_duration(
    Qt3DAnimation::Animation::AnimationClip *self,
    float value) {
  self->m_duration = value;
}

//  reads the data member qsizetype
//      Qt3DAnimation::Animation::AnimationClip::m_channelComponentCount
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_13Qt3DAnimation9Animation13AnimationClip23m_channelComponentCount(
    Qt3DAnimation::Animation::AnimationClip *self) {
  return self->m_channelComponentCount;
}

//  writes the data member qsizetype
//      Qt3DAnimation::Animation::AnimationClip::m_channelComponentCount
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation13AnimationClip23m_channelComponentCount(
    Qt3DAnimation::Animation::AnimationClip *self,
    qsizetype value) {
  self->m_channelComponentCount = value;
}

//  reads the data member Qt3DCore::QNodeIdVector
//      Qt3DAnimation::Animation::AnimationClip::m_dependingAnimators
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_13Qt3DAnimation9Animation13AnimationClip20m_dependingAnimators(
    Qt3DAnimation::Animation::AnimationClip *self) {
  return &self->m_dependingAnimators;
}

//  writes the data member Qt3DCore::QNodeIdVector
//      Qt3DAnimation::Animation::AnimationClip::m_dependingAnimators
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation13AnimationClip20m_dependingAnimators(
    Qt3DAnimation::Animation::AnimationClip *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->m_dependingAnimators = *value;
}

//  reads the data member Qt3DCore::QNodeIdVector
//      Qt3DAnimation::Animation::AnimationClip::m_dependingBlendedAnimators
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_13Qt3DAnimation9Animation13AnimationClip27m_dependingBlendedAnimators(
    Qt3DAnimation::Animation::AnimationClip *self) {
  return &self->m_dependingBlendedAnimators;
}

//  writes the data member Qt3DCore::QNodeIdVector
//      Qt3DAnimation::Animation::AnimationClip::m_dependingBlendedAnimators
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation13AnimationClip27m_dependingBlendedAnimators(
    Qt3DAnimation::Animation::AnimationClip *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->m_dependingBlendedAnimators = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Qt3DAnimation::Animation::AnimationClip::loadAnimation()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13AnimationClip13loadAnimationEv(
    Qt3DAnimation::Animation::AnimationClip *self) {
  self->loadAnimation();
}

//  void Qt3DAnimation::Animation::AnimationClip::loadAnimationFromUrl()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation13AnimationClip20loadAnimationFromUrlEv(
    Qt3DAnimation::Animation::AnimationClip *self) {
  self->loadAnimationFromUrl();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::AnimationClip, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_AnimationClip() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::AnimationClip>());
}
