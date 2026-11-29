//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrangemodel_impl.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)
#include <QtCore/qrangemodel.h>

//  QRangeModelDetails::ConnectionStorage::~ConnectionStorage()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRangeModelDetails17ConnectionStorageD1Ev(
    QRangeModelDetails::ConnectionStorage *self) {
  delete self;
}

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)

//  QRangeModelDetails::ConnectionStorage::ConnectionStorage()
extern "C" Q_DECL_EXPORT
QRangeModelDetails::ConnectionStorage *ritual_ZN18QRangeModelDetails17ConnectionStorageC1Ev() {
  return new QRangeModelDetails::ConnectionStorage();
}

//  reads the data member AutoConnectContext *
//      QRangeModelDetails::ConnectionStorage::context
extern "C" Q_DECL_EXPORT
QRangeModelDetails::AutoConnectContext *ritual_get_18QRangeModelDetails17ConnectionStorage7context(
    QRangeModelDetails::ConnectionStorage *self) {
  return self->context;
}

//  writes the data member AutoConnectContext *
//      QRangeModelDetails::ConnectionStorage::context
extern "C" Q_DECL_EXPORT
void ritual_set_18QRangeModelDetails17ConnectionStorage7context(
    QRangeModelDetails::ConnectionStorage *self,
    QRangeModelDetails::AutoConnectContext *value) {
  self->context = value;
}

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)
