//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QStencilTestArgumentsForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QStencilTestArgumentsForeign20qt_qmlMarker_foreignEv(
    QStencilTestArgumentsForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QStencilTestArgumentsForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QStencilTestArgumentsForeign24qt_qmlMarker_uncreatableEv(
    QStencilTestArgumentsForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QStencilTestArgumentsForeign::~QStencilTestArgumentsForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QStencilTestArgumentsForeignD1Ev(
    QStencilTestArgumentsForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QStencilTestArgumentsForeign::QStencilTestArgumentsForeign()
extern "C" Q_DECL_EXPORT
QStencilTestArgumentsForeign *ritual_ZN28QStencilTestArgumentsForeignC1Ev() {
  return new QStencilTestArgumentsForeign();
}

//  QStencilTestArgumentsForeign::QStencilTestArgumentsForeign(const
//      QStencilTestArgumentsForeign &other)
extern "C" Q_DECL_EXPORT
QStencilTestArgumentsForeign *ritual_ZN28QStencilTestArgumentsForeignC1ERKS_(
    const QStencilTestArgumentsForeign *other) {
  return new QStencilTestArgumentsForeign(*other);
}
