//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSceneLoaderForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSceneLoaderForeign20qt_qmlMarker_foreignEv(
    QSceneLoaderForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QSceneLoaderForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSceneLoaderForeign21qt_qmlMarker_extendedEv(
    QSceneLoaderForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QSceneLoaderForeign::~QSceneLoaderForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSceneLoaderForeignD1Ev(QSceneLoaderForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSceneLoaderForeign::QSceneLoaderForeign()
extern "C" Q_DECL_EXPORT
QSceneLoaderForeign *ritual_ZN19QSceneLoaderForeignC1Ev() {
  return new QSceneLoaderForeign();
}

//  QSceneLoaderForeign::QSceneLoaderForeign(const QSceneLoaderForeign
//      &other)
extern "C" Q_DECL_EXPORT
QSceneLoaderForeign *ritual_ZN19QSceneLoaderForeignC1ERKS_(
    const QSceneLoaderForeign *other) {
  return new QSceneLoaderForeign(*other);
}
