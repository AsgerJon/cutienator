//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QAbstractTextureForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAbstractTextureForeign24qt_qmlMarker_uncreatableEv(
    QAbstractTextureForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  void QAbstractTextureForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAbstractTextureForeign20qt_qmlMarker_foreignEv(
    QAbstractTextureForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QAbstractTextureForeign::~QAbstractTextureForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAbstractTextureForeignD1Ev(QAbstractTextureForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractTextureForeign::QAbstractTextureForeign()
extern "C" Q_DECL_EXPORT
QAbstractTextureForeign *ritual_ZN23QAbstractTextureForeignC1Ev() {
  return new QAbstractTextureForeign();
}

//  QAbstractTextureForeign::QAbstractTextureForeign(const
//      QAbstractTextureForeign &other)
extern "C" Q_DECL_EXPORT
QAbstractTextureForeign *ritual_ZN23QAbstractTextureForeignC1ERKS_(
    const QAbstractTextureForeign *other) {
  return new QAbstractTextureForeign(*other);
}
