//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void ForeignWebEngineHistoryModel::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN28ForeignWebEngineHistoryModel20qt_qmlMarker_foreignEv(
    ForeignWebEngineHistoryModel *self) {
  self->qt_qmlMarker_foreign();
}

//  void ForeignWebEngineHistoryModel::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN28ForeignWebEngineHistoryModel24qt_qmlMarker_uncreatableEv(
    ForeignWebEngineHistoryModel *self) {
  self->qt_qmlMarker_uncreatable();
}

//  ForeignWebEngineHistoryModel::~ForeignWebEngineHistoryModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN28ForeignWebEngineHistoryModelD1Ev(
    ForeignWebEngineHistoryModel *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ForeignWebEngineHistoryModel::ForeignWebEngineHistoryModel()
extern "C" Q_DECL_EXPORT
ForeignWebEngineHistoryModel *ritual_ZN28ForeignWebEngineHistoryModelC1Ev() {
  return new ForeignWebEngineHistoryModel();
}

//  ForeignWebEngineHistoryModel::ForeignWebEngineHistoryModel(const
//      ForeignWebEngineHistoryModel &other)
extern "C" Q_DECL_EXPORT
ForeignWebEngineHistoryModel *ritual_ZN28ForeignWebEngineHistoryModelC1ERKS_(
    const ForeignWebEngineHistoryModel *other) {
  return new ForeignWebEngineHistoryModel(*other);
}
