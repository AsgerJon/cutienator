//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QTexture1DArrayForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTexture1DArrayForeign20qt_qmlMarker_foreignEv(
    QTexture1DArrayForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QTexture1DArrayForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTexture1DArrayForeign21qt_qmlMarker_extendedEv(
    QTexture1DArrayForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QTexture1DArrayForeign::~QTexture1DArrayForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTexture1DArrayForeignD1Ev(QTexture1DArrayForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTexture1DArrayForeign::QTexture1DArrayForeign()
extern "C" Q_DECL_EXPORT
QTexture1DArrayForeign *ritual_ZN22QTexture1DArrayForeignC1Ev() {
  return new QTexture1DArrayForeign();
}

//  QTexture1DArrayForeign::QTexture1DArrayForeign(const
//      QTexture1DArrayForeign &other)
extern "C" Q_DECL_EXPORT
QTexture1DArrayForeign *ritual_ZN22QTexture1DArrayForeignC1ERKS_(
    const QTexture1DArrayForeign *other) {
  return new QTexture1DArrayForeign(*other);
}
