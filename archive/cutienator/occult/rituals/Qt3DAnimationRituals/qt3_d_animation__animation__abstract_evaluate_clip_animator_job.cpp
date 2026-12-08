//  Written by hand on 2026-11-25 from
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/abstractevaluateclipanimatorjob_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt's library offers nothing of this class by name, and it has no
//  inline function and no virtual function of its own, so no ritual is
//  written.
//  Not written: the protected constructor and setPostFrameData (takes a
//  QList).
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/abstractevaluateclipanimatorjob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/abstractevaluateclipanimatorjob_p.h>
#include <Qt3DCore/private/qaspectjob_p.h>
#include <Qt3DCore/private/qaspectmanager_p.h>
#include <Qt3DCore/private/qskeleton_p.h>
#include <Qt3DAnimation/qabstractclipanimator.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/animation/backend/abstractevaluateclipanimatorjob.cpp, line 15, as local:abstractevaluateclipanimatorjob.cpp:AbstractEvaluateClipAnimatorJobPrivate
namespace Qt3DAnimation::Animation {
class AbstractEvaluateClipAnimatorJobPrivate : public Qt3DCore::QAspectJobPrivate
{
public:
    AbstractEvaluateClipAnimatorJobPrivate() { }
    ~AbstractEvaluateClipAnimatorJobPrivate() override { }

    void postFrame(Qt3DCore::QAspectManager *manager) override;

    AnimationRecord m_record;
    QVector<AnimationCallbackAndValue> m_callbacks;
};
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/abstractevaluateclipanimatorjob.cpp, line 50, as local:abstractevaluateclipanimatorjob.cpp:AbstractEvaluateClipAnimatorJobPrivate::postFrame
namespace Qt3DAnimation::Animation {
inline void AbstractEvaluateClipAnimatorJobPrivate::postFrame(Qt3DCore::QAspectManager *manager)
{
    if (m_record.animatorId.isNull())
        return;

    for (auto targetData : std::as_const(m_record.targetChanges)) {
        Qt3DCore::QNode *node = manager->lookupNode(targetData.targetId);
        if (node)
            node->setProperty(targetData.propertyName, targetData.value);
    }

    for (auto skeletonData : std::as_const(m_record.skeletonChanges)) {
        Qt3DCore::QAbstractSkeleton *node = qobject_cast<Qt3DCore::QAbstractSkeleton *>(manager->lookupNode(skeletonData.first));
        if (node) {
            auto d = Qt3DCore::QAbstractSkeletonPrivate::get(node);
            d->m_localPoses = skeletonData.second;
            d->update();
        }
    }

    QAbstractClipAnimator *animator = qobject_cast<QAbstractClipAnimator *>(manager->lookupNode(m_record.animatorId));
    if (animator) {
        if (isValidNormalizedTime(m_record.normalizedTime))
            animator->setNormalizedTime(m_record.normalizedTime);
        if (m_record.finalFrame)
            animator->setRunning(false);
    }

    for (const AnimationCallbackAndValue &callback: std::as_const(m_callbacks)) {
        if (callback.callback)
            callback.callback->valueChanged(callback.value);
    }

    m_record = {};
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/abstractevaluateclipanimatorjob.cpp, line 32, as _ZN13Qt3DAnimation9Animation31AbstractEvaluateClipAnimatorJob16setPostFrameDataERKNS0_15AnimationRecordERK5QListINS0_25AnimationCallbackAndValueEE
namespace Qt3DAnimation::Animation {
inline void AbstractEvaluateClipAnimatorJob::setPostFrameData(const AnimationRecord &record, const QVector<AnimationCallbackAndValue> &callbacks)
{
    auto mainThreadCB = callbacks;
    mainThreadCB.erase(std::remove_if(mainThreadCB.begin(), mainThreadCB.end(), [](const AnimationCallbackAndValue &callback) {
                        if (callback.flags.testFlag(QAnimationCallback::OnThreadPool)) {
                            // call these now and remove them from the list
                            callback.callback->valueChanged(callback.value);
                            return true;
                        }
                        return false;
                    }), mainThreadCB.end());
    // Should now only have callbacks to be called on main thread

    Q_D(AbstractEvaluateClipAnimatorJob);
    d->m_record = record;
    d->m_callbacks = mainThreadCB;
}
}  // namespace Qt3DAnimation::Animation
//  -----------------------------------------------------------------------

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DAnimation/private/animationutils_p.h>
#include <QtCore/qlist.h>

//  void Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob::setPostFr
//      ameData(const AnimationRecord &record, const
//      QVector<AnimationCallbackAndValue> &callbacks)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation31AbstractEvaluateClipAnimatorJob16setPostFrameDataERKNS0_15AnimationRecordERK5QListINS0_25AnimationCallbackAndValueEE(
    Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob *self,
    const Qt3DAnimation::Animation::AnimationRecord *record,
    const QList<Qt3DAnimation::Animation::AnimationCallbackAndValue> *callbacks) {
  self->setPostFrameData(*record, *callbacks);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_AbstractEvaluateClipAnimatorJob() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob>());
}
