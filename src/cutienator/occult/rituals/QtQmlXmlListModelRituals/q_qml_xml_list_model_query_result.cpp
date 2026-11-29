//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlXmlListModel/6.12.0/QtQmlXmlListModel/private/qqmlxmllistmodel_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQmlXmlListModel/6.12.0/QtQmlXmlListModel/private/qtqmlxmllistmodelglobal_p.h>
#include <QtQmlXmlListModel/QtQmlXmlListModel>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlXmlListModel/6.12.0/QtQmlXmlListModel/private/qqmlxmllistmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlXmlListModelQueryResult::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlXmlListModelQueryResult22qt_qmlMarker_anonymousEv(
    QQmlXmlListModelQueryResult *self) {
  self->qt_qmlMarker_anonymous();
}

//  QQmlXmlListModelQueryResult::~QQmlXmlListModelQueryResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlXmlListModelQueryResultD1Ev(
    QQmlXmlListModelQueryResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlXmlListModelQueryResult::QQmlXmlListModelQueryResult()
extern "C" Q_DECL_EXPORT
QQmlXmlListModelQueryResult *ritual_ZN27QQmlXmlListModelQueryResultC1Ev() {
  return new QQmlXmlListModelQueryResult();
}

//  QQmlXmlListModelQueryResult::QQmlXmlListModelQueryResult(const
//      QQmlXmlListModelQueryResult &other)
extern "C" Q_DECL_EXPORT
QQmlXmlListModelQueryResult *ritual_ZN27QQmlXmlListModelQueryResultC1ERKS_(
    const QQmlXmlListModelQueryResult *other) {
  return new QQmlXmlListModelQueryResult(*other);
}

//  reads the data member int QQmlXmlListModelQueryResult::queryId
extern "C" Q_DECL_EXPORT
int ritual_get_27QQmlXmlListModelQueryResult7queryId(
    QQmlXmlListModelQueryResult *self) {
  return self->queryId;
}

//  writes the data member int QQmlXmlListModelQueryResult::queryId
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlXmlListModelQueryResult7queryId(
    QQmlXmlListModelQueryResult *self,
    int value) {
  self->queryId = value;
}
