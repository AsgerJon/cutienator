//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSvgAnimatedStyle::QSvgAnimatedStyle()
extern "C" Q_DECL_EXPORT
QSvgAnimatedStyle *ritual_ZN17QSvgAnimatedStyleC1Ev() {
  return new QSvgAnimatedStyle();
}

//  QSvgAnimatedStyle::~QSvgAnimatedStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSvgAnimatedStyleD1Ev(QSvgAnimatedStyle *self) {
  delete self;
}

//  void QSvgAnimatedStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSvgAnimatedStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgAnimatedStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->apply(p, node, *states);
}

//  void QSvgAnimatedStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSvgAnimatedStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgAnimatedStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->revert(p, *states);
}

//  void QSvgAnimatedStyle::savePaintingState(const QPainter *p, const
//      QSvgNode *node, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSvgAnimatedStyle17savePaintingStateEPK8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgAnimatedStyle *self,
    const QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->savePaintingState(p, node, *states);
}

//  void QSvgAnimatedStyle::fetchStyleState(const QSvgAbstractAnimation
//      *animation, QSvgStyleState &currentStyle)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSvgAnimatedStyle15fetchStyleStateEPK21QSvgAbstractAnimationR14QSvgStyleState(
    QSvgAnimatedStyle *self,
    const QSvgAbstractAnimation *animation,
    QSvgStyleState *currentStyle) {
  self->fetchStyleState(animation, *currentStyle);
}

//  void QSvgAnimatedStyle::applyStyle(QPainter *p, QSvgExtraStates &states,
//      const QSvgStyleState &currentStyle)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSvgAnimatedStyle10applyStyleEP8QPainterR15QSvgExtraStatesRK14QSvgStyleState(
    QSvgAnimatedStyle *self,
    QPainter *p,
    QSvgExtraStates *states,
    const QSvgStyleState *currentStyle) {
  self->applyStyle(p, *states, *currentStyle);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qtransform.h>

//  QSvgAnimatedStyle::QSvgAnimatedStyle(const QSvgAnimatedStyle &other)
extern "C" Q_DECL_EXPORT
QSvgAnimatedStyle *ritual_ZN17QSvgAnimatedStyleC1ERKS_(
    const QSvgAnimatedStyle *other) {
  return new QSvgAnimatedStyle(*other);
}

//  reads the data member QTransform QSvgAnimatedStyle::m_worldTransform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_17QSvgAnimatedStyle16m_worldTransform(
    QSvgAnimatedStyle *self) {
  return &self->m_worldTransform;
}

//  writes the data member QTransform QSvgAnimatedStyle::m_worldTransform
extern "C" Q_DECL_EXPORT
void ritual_set_17QSvgAnimatedStyle16m_worldTransform(
    QSvgAnimatedStyle *self,
    const QTransform *value) {
  self->m_worldTransform = *value;
}

//  reads the data member QTransform QSvgAnimatedStyle::m_transformToNode
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_17QSvgAnimatedStyle17m_transformToNode(
    QSvgAnimatedStyle *self) {
  return &self->m_transformToNode;
}

//  writes the data member QTransform QSvgAnimatedStyle::m_transformToNode
extern "C" Q_DECL_EXPORT
void ritual_set_17QSvgAnimatedStyle17m_transformToNode(
    QSvgAnimatedStyle *self,
    const QTransform *value) {
  self->m_transformToNode = *value;
}

//  reads the data member QSvgStyleState QSvgAnimatedStyle::m_static
extern "C" Q_DECL_EXPORT
QSvgStyleState *ritual_get_17QSvgAnimatedStyle8m_static(
    QSvgAnimatedStyle *self) {
  return &self->m_static;
}

//  writes the data member QSvgStyleState QSvgAnimatedStyle::m_static
extern "C" Q_DECL_EXPORT
void ritual_set_17QSvgAnimatedStyle8m_static(
    QSvgAnimatedStyle *self,
    const QSvgStyleState *value) {
  self->m_static = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgAnimatedStyle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgAnimatedStyle() {
  return new QMetaType(QMetaType::fromType<QSvgAnimatedStyle>());
}
