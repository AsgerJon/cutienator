//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/entityaccumulator_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/entityaccumulator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <functional>
#include <QtCore/QList>

//  Qt3DRender::Render::EntityAccumulator::EntityAccumulator(NodeManagers
//      *manager)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EntityAccumulator *ritual_ZN10Qt3DRender6Render17EntityAccumulatorC1EPNS0_12NodeManagersE(
    Qt3DRender::Render::NodeManagers *manager) {
  return new Qt3DRender::Render::EntityAccumulator(manager);
}

//  Qt3DRender::Render::EntityAccumulator::EntityAccumulator(std::function<bo
//      ol (Entity *)> predicate, NodeManagers *manager)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EntityAccumulator *ritual_ZN10Qt3DRender6Render17EntityAccumulatorC1ESt8functionIFbPNS0_6EntityEEEPNS0_12NodeManagersE(
    const std::function<bool (Qt3DRender::Render::Entity *)> *predicate,
    Qt3DRender::Render::NodeManagers *manager) {
  return new Qt3DRender::Render::EntityAccumulator(*predicate, manager);
}

//  QList<Entity *> Qt3DRender::Render::EntityAccumulator::apply(Entity
//      *root) const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::Render::Entity *> *ritual_ZNK10Qt3DRender6Render17EntityAccumulator5applyEPNS0_6EntityE(
    const Qt3DRender::Render::EntityAccumulator *self,
    Qt3DRender::Render::Entity *root) {
  return new QList<Qt3DRender::Render::Entity *>(self->apply(root));
}

//  Qt3DRender::Render::EntityAccumulator::~EntityAccumulator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render17EntityAccumulatorD1Ev(
    Qt3DRender::Render::EntityAccumulator *self) {
  delete self;
}

//  a QList<Qt3DRender::Render::Entity *> a ritual of
//      Qt3DRender::Render::EntityAccumulator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_EntityAccumulator__QList_Qt3DRender_Render_Entity(
    QList<Qt3DRender::Render::Entity *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::EntityAccumulator::EntityAccumulator(const
//      Qt3DRender::Render::EntityAccumulator &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EntityAccumulator *ritual_ZN10Qt3DRender6Render17EntityAccumulatorC1ERKS1_(
    const Qt3DRender::Render::EntityAccumulator *other) {
  return new Qt3DRender::Render::EntityAccumulator(*other);
}

//  reads the data member NodeManagers *
//      Qt3DRender::Render::EntityAccumulator::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_get_10Qt3DRender6Render17EntityAccumulator9m_manager(
    Qt3DRender::Render::EntityAccumulator *self) {
  return self->m_manager;
}

//  writes the data member NodeManagers *
//      Qt3DRender::Render::EntityAccumulator::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17EntityAccumulator9m_manager(
    Qt3DRender::Render::EntityAccumulator *self,
    Qt3DRender::Render::NodeManagers *value) {
  self->m_manager = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::EntityAccumulator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_EntityAccumulator() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::EntityAccumulator>());
}
