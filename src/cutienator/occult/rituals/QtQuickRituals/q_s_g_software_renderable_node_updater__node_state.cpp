//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgsoftwarerenderablenodeupdater_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgsoftwarerenderablenodeupdater_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qregion.h>
#include <QtGui/qtransform.h>

//  QSGSoftwareRenderableNodeUpdater::NodeState::NodeState()
extern "C" Q_DECL_EXPORT
QSGSoftwareRenderableNodeUpdater::NodeState *ritual_ZN32QSGSoftwareRenderableNodeUpdater9NodeStateC1Ev() {
  return new QSGSoftwareRenderableNodeUpdater::NodeState();
}

//  reads the data member float
//      QSGSoftwareRenderableNodeUpdater::NodeState::opacity
extern "C" Q_DECL_EXPORT
float ritual_get_32QSGSoftwareRenderableNodeUpdater9NodeState7opacity(
    QSGSoftwareRenderableNodeUpdater::NodeState *self) {
  return self->opacity;
}

//  writes the data member float
//      QSGSoftwareRenderableNodeUpdater::NodeState::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_32QSGSoftwareRenderableNodeUpdater9NodeState7opacity(
    QSGSoftwareRenderableNodeUpdater::NodeState *self,
    float value) {
  self->opacity = value;
}

//  reads the data member QRegion
//      QSGSoftwareRenderableNodeUpdater::NodeState::clip
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_32QSGSoftwareRenderableNodeUpdater9NodeState4clip(
    QSGSoftwareRenderableNodeUpdater::NodeState *self) {
  return &self->clip;
}

//  writes the data member QRegion
//      QSGSoftwareRenderableNodeUpdater::NodeState::clip
extern "C" Q_DECL_EXPORT
void ritual_set_32QSGSoftwareRenderableNodeUpdater9NodeState4clip(
    QSGSoftwareRenderableNodeUpdater::NodeState *self,
    const QRegion *value) {
  self->clip = *value;
}

//  reads the data member bool
//      QSGSoftwareRenderableNodeUpdater::NodeState::hasClip
extern "C" Q_DECL_EXPORT
bool ritual_get_32QSGSoftwareRenderableNodeUpdater9NodeState7hasClip(
    QSGSoftwareRenderableNodeUpdater::NodeState *self) {
  return self->hasClip;
}

//  writes the data member bool
//      QSGSoftwareRenderableNodeUpdater::NodeState::hasClip
extern "C" Q_DECL_EXPORT
void ritual_set_32QSGSoftwareRenderableNodeUpdater9NodeState7hasClip(
    QSGSoftwareRenderableNodeUpdater::NodeState *self,
    bool value) {
  self->hasClip = value;
}

//  reads the data member QTransform
//      QSGSoftwareRenderableNodeUpdater::NodeState::transform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_32QSGSoftwareRenderableNodeUpdater9NodeState9transform(
    QSGSoftwareRenderableNodeUpdater::NodeState *self) {
  return &self->transform;
}

//  writes the data member QTransform
//      QSGSoftwareRenderableNodeUpdater::NodeState::transform
extern "C" Q_DECL_EXPORT
void ritual_set_32QSGSoftwareRenderableNodeUpdater9NodeState9transform(
    QSGSoftwareRenderableNodeUpdater::NodeState *self,
    const QTransform *value) {
  self->transform = *value;
}

//  reads the data member QSGNode *
//      QSGSoftwareRenderableNodeUpdater::NodeState::parent
extern "C" Q_DECL_EXPORT
QSGNode *ritual_get_32QSGSoftwareRenderableNodeUpdater9NodeState6parent(
    QSGSoftwareRenderableNodeUpdater::NodeState *self) {
  return self->parent;
}

//  writes the data member QSGNode *
//      QSGSoftwareRenderableNodeUpdater::NodeState::parent
extern "C" Q_DECL_EXPORT
void ritual_set_32QSGSoftwareRenderableNodeUpdater9NodeState6parent(
    QSGSoftwareRenderableNodeUpdater::NodeState *self,
    QSGNode *value) {
  self->parent = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGSoftwareRenderableNodeUpdater::NodeState::~NodeState()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QSGSoftwareRenderableNodeUpdater9NodeStateD1Ev(
    QSGSoftwareRenderableNodeUpdater::NodeState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGSoftwareRenderableNodeUpdater::NodeState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGSoftwareRenderableNodeUpdater_NodeState() {
  return new QMetaType(QMetaType::fromType<QSGSoftwareRenderableNodeUpdater::NodeState>());
}
