//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuickScene2D/6.12.0/Qt3DQuickScene2D/private/qscene2d_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickScene2D/6.12.0/Qt3DQuickScene2D/private/qt3dquickscene2d_global_p.h>
#include <Qt3DQuickScene2D/Qt3DQuickScene2D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickScene2D/6.12.0/Qt3DQuickScene2D/private/qscene2d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void Qt3DRender::Quick::QScene2dForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick15QScene2dForeign20qt_qmlMarker_foreignEv(
    Qt3DRender::Quick::QScene2dForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void Qt3DRender::Quick::QScene2dForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick15QScene2dForeign21qt_qmlMarker_extendedEv(
    Qt3DRender::Quick::QScene2dForeign *self) {
  self->qt_qmlMarker_extended();
}

//  Qt3DRender::Quick::QScene2dForeign::~QScene2dForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick15QScene2dForeignD1Ev(
    Qt3DRender::Quick::QScene2dForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Quick::QScene2dForeign::QScene2dForeign()
extern "C" Q_DECL_EXPORT
Qt3DRender::Quick::QScene2dForeign *ritual_ZN10Qt3DRender5Quick15QScene2dForeignC1Ev() {
  return new Qt3DRender::Quick::QScene2dForeign();
}

//  Qt3DRender::Quick::QScene2dForeign::QScene2dForeign(const
//      Qt3DRender::Quick::QScene2dForeign &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Quick::QScene2dForeign *ritual_ZN10Qt3DRender5Quick15QScene2dForeignC1ERKS1_(
    const Qt3DRender::Quick::QScene2dForeign *other) {
  return new Qt3DRender::Quick::QScene2dForeign(*other);
}
