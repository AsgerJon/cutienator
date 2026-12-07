//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickclipnode_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickclipnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>

//  QQuickDefaultClipNode::QQuickDefaultClipNode(const QRectF &a0)
extern "C" Q_DECL_EXPORT
QQuickDefaultClipNode *ritual_ZN21QQuickDefaultClipNodeC1ERK6QRectF(
    const QRectF *a0) {
  return new QQuickDefaultClipNode(*a0);
}

//  void QQuickDefaultClipNode::setRect(const QRectF &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDefaultClipNode7setRectERK6QRectF(
    QQuickDefaultClipNode *self,
    const QRectF *a0) {
  self->setRect(*a0);
}

//  QRectF QQuickDefaultClipNode::rect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK21QQuickDefaultClipNode4rectEv(
    const QQuickDefaultClipNode *self) {
  return new QRectF(self->rect());
}

//  void QQuickDefaultClipNode::setRadius(qreal radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDefaultClipNode9setRadiusEd(
    QQuickDefaultClipNode *self,
    qreal radius) {
  self->setRadius(radius);
}

//  qreal QQuickDefaultClipNode::radius() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QQuickDefaultClipNode6radiusEv(
    const QQuickDefaultClipNode *self) {
  return self->radius();
}

//  void QQuickDefaultClipNode::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDefaultClipNode6updateEv(QQuickDefaultClipNode *self) {
  self->update();
}

//  void QQuickDefaultClipNode::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDefaultClipNode14updateGeometryEv(
    QQuickDefaultClipNode *self) {
  self->updateGeometry();
}

//  void QQuickDefaultClipNode::update()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QQuickDefaultClipNode6updateEv(
    QQuickDefaultClipNode *self) {
  self->QQuickDefaultClipNode::update();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QRectF QQuickDefaultClipNode::m_rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_21QQuickDefaultClipNode6m_rect(
    QQuickDefaultClipNode *self) {
  return &self->m_rect;
}

//  writes the data member QRectF QQuickDefaultClipNode::m_rect
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickDefaultClipNode6m_rect(
    QQuickDefaultClipNode *self,
    const QRectF *value) {
  self->m_rect = *value;
}

//  reads the data member qreal QQuickDefaultClipNode::m_radius
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickDefaultClipNode8m_radius(
    QQuickDefaultClipNode *self) {
  return self->m_radius;
}

//  writes the data member qreal QQuickDefaultClipNode::m_radius
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickDefaultClipNode8m_radius(
    QQuickDefaultClipNode *self,
    qreal value) {
  self->m_radius = value;
}

//  reads the data member uint QQuickDefaultClipNode::m_dirty_geometry
extern "C" Q_DECL_EXPORT
uint ritual_get_21QQuickDefaultClipNode16m_dirty_geometry(
    QQuickDefaultClipNode *self) {
  return self->m_dirty_geometry;
}

//  writes the data member uint QQuickDefaultClipNode::m_dirty_geometry
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickDefaultClipNode16m_dirty_geometry(
    QQuickDefaultClipNode *self,
    uint value) {
  self->m_dirty_geometry = value;
}

//  reads the data member uint QQuickDefaultClipNode::m_reserved
extern "C" Q_DECL_EXPORT
uint ritual_get_21QQuickDefaultClipNode10m_reserved(
    QQuickDefaultClipNode *self) {
  return self->m_reserved;
}

//  writes the data member uint QQuickDefaultClipNode::m_reserved
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickDefaultClipNode10m_reserved(
    QQuickDefaultClipNode *self,
    uint value) {
  self->m_reserved = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickDefaultClipNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickDefaultClipNode() {
  return new QMetaType(QMetaType::fromType<QQuickDefaultClipNode>());
}
