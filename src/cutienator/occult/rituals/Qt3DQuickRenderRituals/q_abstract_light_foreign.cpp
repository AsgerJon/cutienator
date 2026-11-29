//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QAbstractLightForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractLightForeign24qt_qmlMarker_uncreatableEv(
    QAbstractLightForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  void QAbstractLightForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractLightForeign20qt_qmlMarker_foreignEv(
    QAbstractLightForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QAbstractLightForeign::~QAbstractLightForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractLightForeignD1Ev(QAbstractLightForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractLightForeign::QAbstractLightForeign()
extern "C" Q_DECL_EXPORT
QAbstractLightForeign *ritual_ZN21QAbstractLightForeignC1Ev() {
  return new QAbstractLightForeign();
}

//  QAbstractLightForeign::QAbstractLightForeign(const QAbstractLightForeign
//      &other)
extern "C" Q_DECL_EXPORT
QAbstractLightForeign *ritual_ZN21QAbstractLightForeignC1ERKS_(
    const QAbstractLightForeign *other) {
  return new QAbstractLightForeign(*other);
}
