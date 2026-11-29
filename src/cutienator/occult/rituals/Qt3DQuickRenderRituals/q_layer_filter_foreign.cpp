//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QLayerFilterForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLayerFilterForeign20qt_qmlMarker_foreignEv(
    QLayerFilterForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QLayerFilterForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLayerFilterForeign21qt_qmlMarker_extendedEv(
    QLayerFilterForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QLayerFilterForeign::~QLayerFilterForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLayerFilterForeignD1Ev(QLayerFilterForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLayerFilterForeign::QLayerFilterForeign()
extern "C" Q_DECL_EXPORT
QLayerFilterForeign *ritual_ZN19QLayerFilterForeignC1Ev() {
  return new QLayerFilterForeign();
}

//  QLayerFilterForeign::QLayerFilterForeign(const QLayerFilterForeign
//      &other)
extern "C" Q_DECL_EXPORT
QLayerFilterForeign *ritual_ZN19QLayerFilterForeignC1ERKS_(
    const QLayerFilterForeign *other) {
  return new QLayerFilterForeign(*other);
}
