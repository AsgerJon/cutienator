//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QShaderDataForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QShaderDataForeign20qt_qmlMarker_foreignEv(
    QShaderDataForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QShaderDataForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QShaderDataForeign24qt_qmlMarker_uncreatableEv(
    QShaderDataForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QShaderDataForeign::~QShaderDataForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QShaderDataForeignD1Ev(QShaderDataForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QShaderDataForeign::QShaderDataForeign()
extern "C" Q_DECL_EXPORT
QShaderDataForeign *ritual_ZN18QShaderDataForeignC1Ev() {
  return new QShaderDataForeign();
}

//  QShaderDataForeign::QShaderDataForeign(const QShaderDataForeign &other)
extern "C" Q_DECL_EXPORT
QShaderDataForeign *ritual_ZN18QShaderDataForeignC1ERKS_(
    const QShaderDataForeign *other) {
  return new QShaderDataForeign(*other);
}
