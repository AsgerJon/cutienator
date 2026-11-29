//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/renderstates_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/renderstates_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::Dithering::~Dithering()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render9DitheringD1Ev(
    Qt3DRender::Render::Dithering *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::Dithering::Dithering()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Dithering *ritual_ZN10Qt3DRender6Render9DitheringC1Ev() {
  return new Qt3DRender::Render::Dithering();
}

//  Qt3DRender::Render::Dithering::Dithering(const
//      Qt3DRender::Render::Dithering &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Dithering *ritual_ZN10Qt3DRender6Render9DitheringC1ERKS1_(
    const Qt3DRender::Render::Dithering *other) {
  return new Qt3DRender::Render::Dithering(*other);
}
