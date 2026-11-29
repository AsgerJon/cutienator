//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qabstractnativeeventfilter.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCore/qabstractnativeeventfilter.h>
#include <QtCore/qbytearray.h>

//  QAbstractNativeEventFilter::~QAbstractNativeEventFilter()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractNativeEventFilterD1Ev(
    QAbstractNativeEventFilter *self) {
  delete self;
}

//  bool QAbstractNativeEventFilter::nativeEventFilter(const QByteArray
//      &eventType, void *message, qintptr *result)
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QAbstractNativeEventFilter17nativeEventFilterERK10QByteArrayPvPx(
    QAbstractNativeEventFilter *self,
    const QByteArray *eventType,
    void *message,
    qintptr *result) {
  return self->nativeEventFilter(*eventType, message, result);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  reads the data member QAbstractNativeEventFilterPrivate *
//      QAbstractNativeEventFilter::d
extern "C" Q_DECL_EXPORT
QAbstractNativeEventFilterPrivate *ritual_get_26QAbstractNativeEventFilter1d(
    QAbstractNativeEventFilter *self) {
  return self->d;
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  writes the data member QAbstractNativeEventFilterPrivate *
//      QAbstractNativeEventFilter::d
extern "C" Q_DECL_EXPORT
void ritual_set_26QAbstractNativeEventFilter1d(
    QAbstractNativeEventFilter *self,
    QAbstractNativeEventFilterPrivate *value) {
  self->d = value;
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  QList<QAbstractNativeEventFilter *>::QList()
extern "C" Q_DECL_EXPORT
QList<QAbstractNativeEventFilter *> *ritual_list_make_QAbstractNativeEventFilter_ptr() {
  return new QList<QAbstractNativeEventFilter *>();
}

//  void QList<QAbstractNativeEventFilter *>::append(const
//      QAbstractNativeEventFilter * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QAbstractNativeEventFilter_ptr(
    QList<QAbstractNativeEventFilter *> *self,
    QAbstractNativeEventFilter *element) {
  self->append(element);
}

//  qsizetype QList<QAbstractNativeEventFilter *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QAbstractNativeEventFilter_ptr(
    const QList<QAbstractNativeEventFilter *> *self) {
  return self->size();
}

//  const QAbstractNativeEventFilter * &QList<QAbstractNativeEventFilter
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QAbstractNativeEventFilter *ritual_list_at_QAbstractNativeEventFilter_ptr(
    const QList<QAbstractNativeEventFilter *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QAbstractNativeEventFilter *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QAbstractNativeEventFilter_ptr(
    QList<QAbstractNativeEventFilter *> *self) {
  delete self;
}
