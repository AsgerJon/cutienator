//  Written by dev_tooling.RitualGenerator from the records of QtQuickTimelin
//  eBlendTrees/6.12.0/QtQuickTimelineBlendTrees/private/qtimelineanimationno
//  de_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQuickTimelineBlendTrees/QtQuickTimelineBlendTrees>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTimelineBlendTrees/6.12.0/QtQuickTimelineBlendTrees/private/qtimelineanimationnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QTimelineAnimationNode::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QTimelineAnimationNode10metaObjectEv(
    const QTimelineAnimationNode *self) {
  return self->metaObject();
}

//  void *QTimelineAnimationNode::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QTimelineAnimationNode11qt_metacastEPKc(
    QTimelineAnimationNode *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTimelineAnimationNode::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QTimelineAnimationNode11qt_metacallEN11QMetaObject4CallEiPPv(
    QTimelineAnimationNode *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTimelineAnimationNode::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QTimelineAnimationNode2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTimelineAnimationNode::tr(s, c, n));
}

//  QTimelineAnimationNode::QTimelineAnimationNode(QObject *parent)
extern "C" Q_DECL_EXPORT
QTimelineAnimationNode *ritual_ZN22QTimelineAnimationNodeC1EP7QObject(
    QObject *parent) {
  return new QTimelineAnimationNode(parent);
}

//  QQuickTimelineAnimation *QTimelineAnimationNode::animation() const
extern "C" Q_DECL_EXPORT
QQuickTimelineAnimation *ritual_ZNK22QTimelineAnimationNode9animationEv(
    const QTimelineAnimationNode *self) {
  return self->animation();
}

//  void QTimelineAnimationNode::setAnimation(QQuickTimelineAnimation
//      *newAnimation)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTimelineAnimationNode12setAnimationEP23QQuickTimelineAnimation(
    QTimelineAnimationNode *self,
    QQuickTimelineAnimation *newAnimation) {
  self->setAnimation(newAnimation);
}

//  QQuickTimeline *QTimelineAnimationNode::timeline() const
extern "C" Q_DECL_EXPORT
QQuickTimeline *ritual_ZNK22QTimelineAnimationNode8timelineEv(
    const QTimelineAnimationNode *self) {
  return self->timeline();
}

//  void QTimelineAnimationNode::setTimeline(QQuickTimeline *newTimeline)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTimelineAnimationNode11setTimelineEP14QQuickTimeline(
    QTimelineAnimationNode *self,
    QQuickTimeline *newTimeline) {
  self->setTimeline(newTimeline);
}

//  qreal QTimelineAnimationNode::currentFrame() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QTimelineAnimationNode12currentFrameEv(
    const QTimelineAnimationNode *self) {
  return self->currentFrame();
}

//  void QTimelineAnimationNode::setCurrentFrame(qreal newCurrentFrame)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTimelineAnimationNode15setCurrentFrameEd(
    QTimelineAnimationNode *self,
    qreal newCurrentFrame) {
  self->setCurrentFrame(newCurrentFrame);
}

//  void QTimelineAnimationNode::animationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTimelineAnimationNode16animationChangedEv(
    QTimelineAnimationNode *self) {
  self->animationChanged();
}

//  void QTimelineAnimationNode::timelineChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTimelineAnimationNode15timelineChangedEv(
    QTimelineAnimationNode *self) {
  self->timelineChanged();
}

//  void QTimelineAnimationNode::currentFrameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTimelineAnimationNode19currentFrameChangedEv(
    QTimelineAnimationNode *self) {
  self->currentFrameChanged();
}

//  void QTimelineAnimationNode::updateFrameData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTimelineAnimationNode15updateFrameDataEv(
    QTimelineAnimationNode *self) {
  self->updateFrameData();
}

//  void QTimelineAnimationNode::updateAnimationTarget()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTimelineAnimationNode21updateAnimationTargetEv(
    QTimelineAnimationNode *self) {
  self->updateAnimationTarget();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qobjectdefs.h>

//  reads the data member QQuickTimelineAnimation *
//      QTimelineAnimationNode::m_animation
extern "C" Q_DECL_EXPORT
QQuickTimelineAnimation *ritual_get_22QTimelineAnimationNode11m_animation(
    QTimelineAnimationNode *self) {
  return self->m_animation;
}

//  writes the data member QQuickTimelineAnimation *
//      QTimelineAnimationNode::m_animation
extern "C" Q_DECL_EXPORT
void ritual_set_22QTimelineAnimationNode11m_animation(
    QTimelineAnimationNode *self,
    QQuickTimelineAnimation *value) {
  self->m_animation = value;
}

//  reads the data member QQuickTimeline * QTimelineAnimationNode::m_timeline
extern "C" Q_DECL_EXPORT
QQuickTimeline *ritual_get_22QTimelineAnimationNode10m_timeline(
    QTimelineAnimationNode *self) {
  return self->m_timeline;
}

//  writes the data member QQuickTimeline *
//      QTimelineAnimationNode::m_timeline
extern "C" Q_DECL_EXPORT
void ritual_set_22QTimelineAnimationNode10m_timeline(
    QTimelineAnimationNode *self,
    QQuickTimeline *value) {
  self->m_timeline = value;
}

//  reads the data member qreal QTimelineAnimationNode::m_currentFrame
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QTimelineAnimationNode14m_currentFrame(
    QTimelineAnimationNode *self) {
  return self->m_currentFrame;
}

//  writes the data member qreal QTimelineAnimationNode::m_currentFrame
extern "C" Q_DECL_EXPORT
void ritual_set_22QTimelineAnimationNode14m_currentFrame(
    QTimelineAnimationNode *self,
    qreal value) {
  self->m_currentFrame = value;
}

//  reads the data member QMetaObject::Connection
//      QTimelineAnimationNode::m_animationDestroyedConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_22QTimelineAnimationNode30m_animationDestroyedConnection(
    QTimelineAnimationNode *self) {
  return &self->m_animationDestroyedConnection;
}

//  writes the data member QMetaObject::Connection
//      QTimelineAnimationNode::m_animationDestroyedConnection
extern "C" Q_DECL_EXPORT
void ritual_set_22QTimelineAnimationNode30m_animationDestroyedConnection(
    QTimelineAnimationNode *self,
    const QMetaObject::Connection *value) {
  self->m_animationDestroyedConnection = *value;
}

//  reads the data member QMetaObject::Connection
//      QTimelineAnimationNode::m_timelineDestroyedConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_22QTimelineAnimationNode29m_timelineDestroyedConnection(
    QTimelineAnimationNode *self) {
  return &self->m_timelineDestroyedConnection;
}

//  writes the data member QMetaObject::Connection
//      QTimelineAnimationNode::m_timelineDestroyedConnection
extern "C" Q_DECL_EXPORT
void ritual_set_22QTimelineAnimationNode29m_timelineDestroyedConnection(
    QTimelineAnimationNode *self,
    const QMetaObject::Connection *value) {
  self->m_timelineDestroyedConnection = *value;
}
