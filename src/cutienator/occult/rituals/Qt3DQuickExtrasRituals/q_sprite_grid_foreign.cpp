//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickExtra
//  s/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquickextras_global_p.h>
#include <Qt3DQuickExtras/Qt3DQuickExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSpriteGridForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSpriteGridForeign20qt_qmlMarker_foreignEv(
    QSpriteGridForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QSpriteGridForeign::~QSpriteGridForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSpriteGridForeignD1Ev(QSpriteGridForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSpriteGridForeign::QSpriteGridForeign()
extern "C" Q_DECL_EXPORT
QSpriteGridForeign *ritual_ZN18QSpriteGridForeignC1Ev() {
  return new QSpriteGridForeign();
}

//  QSpriteGridForeign::QSpriteGridForeign(const QSpriteGridForeign &other)
extern "C" Q_DECL_EXPORT
QSpriteGridForeign *ritual_ZN18QSpriteGridForeignC1ERKS_(
    const QSpriteGridForeign *other) {
  return new QSpriteGridForeign(*other);
}
