//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void Quick3DRayCasterHitForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN26Quick3DRayCasterHitForeign22qt_qmlMarker_anonymousEv(
    Quick3DRayCasterHitForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void Quick3DRayCasterHitForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26Quick3DRayCasterHitForeign20qt_qmlMarker_foreignEv(
    Quick3DRayCasterHitForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  Quick3DRayCasterHitForeign::~Quick3DRayCasterHitForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26Quick3DRayCasterHitForeignD1Ev(
    Quick3DRayCasterHitForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Quick3DRayCasterHitForeign::Quick3DRayCasterHitForeign()
extern "C" Q_DECL_EXPORT
Quick3DRayCasterHitForeign *ritual_ZN26Quick3DRayCasterHitForeignC1Ev() {
  return new Quick3DRayCasterHitForeign();
}

//  Quick3DRayCasterHitForeign::Quick3DRayCasterHitForeign(const
//      Quick3DRayCasterHitForeign &other)
extern "C" Q_DECL_EXPORT
Quick3DRayCasterHitForeign *ritual_ZN26Quick3DRayCasterHitForeignC1ERKS_(
    const Quick3DRayCasterHitForeign *other) {
  return new Quick3DRayCasterHitForeign(*other);
}
