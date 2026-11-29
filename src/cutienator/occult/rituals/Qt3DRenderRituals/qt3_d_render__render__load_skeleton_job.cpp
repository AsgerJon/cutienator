//  Written by hand on 2026-11-25 from
//  Qt3DRender/6.12.0/Qt3DRender/private/loadskeletonjob_p.h, Qt 6.12.0,
//  from Qt's source. Kept as it is when the generator runs again.
//  Qt's library offers nothing of this class by name: only its inline
//  and virtual functions are called, through the object.
//  Not written: the constructor, the other protected functions (not
//  exported), 'd_func' (its private class is not complete in any header
//  Qt installs).
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/loadskeletonjob_p.h>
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
