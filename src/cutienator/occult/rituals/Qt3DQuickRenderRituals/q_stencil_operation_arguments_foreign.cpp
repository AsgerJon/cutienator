//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QStencilOperationArgumentsForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QStencilOperationArgumentsForeign20qt_qmlMarker_foreignEv(
    QStencilOperationArgumentsForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QStencilOperationArgumentsForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QStencilOperationArgumentsForeign24qt_qmlMarker_uncreatableEv(
    QStencilOperationArgumentsForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QStencilOperationArgumentsForeign::~QStencilOperationArgumentsForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QStencilOperationArgumentsForeignD1Ev(
    QStencilOperationArgumentsForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QStencilOperationArgumentsForeign::QStencilOperationArgumentsForeign()
extern "C" Q_DECL_EXPORT
QStencilOperationArgumentsForeign *ritual_ZN33QStencilOperationArgumentsForeignC1Ev() {
  return new QStencilOperationArgumentsForeign();
}

//  QStencilOperationArgumentsForeign::QStencilOperationArgumentsForeign(cons
//      t QStencilOperationArgumentsForeign &other)
extern "C" Q_DECL_EXPORT
QStencilOperationArgumentsForeign *ritual_ZN33QStencilOperationArgumentsForeignC1ERKS_(
    const QStencilOperationArgumentsForeign *other) {
  return new QStencilOperationArgumentsForeign(*other);
}
