//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qsensor.h, Qt 6.12.0. Changes made here are lost.
#include <QtSensors/qsensor.h>
#include <QtCore/qlist.h>

//  qoutputrange::~qoutputrange()
extern "C" Q_DECL_EXPORT
void ritual_ZN12qoutputrangeD1Ev(qoutputrange *self) {
  delete self;
}

//  QList<qoutputrange>::QList()
extern "C" Q_DECL_EXPORT
QList<qoutputrange> *ritual_list_make_qoutputrange() {
  return new QList<qoutputrange>();
}

//  void QList<qoutputrange>::append(const qoutputrange &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_qoutputrange(
    QList<qoutputrange> *self,
    const qoutputrange *element) {
  self->append(*element);
}

//  qsizetype QList<qoutputrange>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_qoutputrange(const QList<qoutputrange> *self) {
  return self->size();
}

//  const qoutputrange &QList<qoutputrange>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
qoutputrange *ritual_list_at_qoutputrange(
    const QList<qoutputrange> *self,
    long long index) {
  return new qoutputrange(self->at(index));
}

//  QList<qoutputrange>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_qoutputrange(QList<qoutputrange> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qoutputrange::qoutputrange()
extern "C" Q_DECL_EXPORT
qoutputrange *ritual_ZN12qoutputrangeC1Ev() {
  return new qoutputrange();
}

//  qoutputrange::qoutputrange(const qoutputrange &other)
extern "C" Q_DECL_EXPORT
qoutputrange *ritual_ZN12qoutputrangeC1ERKS_(const qoutputrange *other) {
  return new qoutputrange(*other);
}

//  reads the data member qreal qoutputrange::minimum
extern "C" Q_DECL_EXPORT
qreal ritual_get_12qoutputrange7minimum(qoutputrange *self) {
  return self->minimum;
}

//  writes the data member qreal qoutputrange::minimum
extern "C" Q_DECL_EXPORT
void ritual_set_12qoutputrange7minimum(qoutputrange *self, qreal value) {
  self->minimum = value;
}

//  reads the data member qreal qoutputrange::maximum
extern "C" Q_DECL_EXPORT
qreal ritual_get_12qoutputrange7maximum(qoutputrange *self) {
  return self->maximum;
}

//  writes the data member qreal qoutputrange::maximum
extern "C" Q_DECL_EXPORT
void ritual_set_12qoutputrange7maximum(qoutputrange *self, qreal value) {
  self->maximum = value;
}

//  reads the data member qreal qoutputrange::accuracy
extern "C" Q_DECL_EXPORT
qreal ritual_get_12qoutputrange8accuracy(qoutputrange *self) {
  return self->accuracy;
}

//  writes the data member qreal qoutputrange::accuracy
extern "C" Q_DECL_EXPORT
void ritual_set_12qoutputrange8accuracy(qoutputrange *self, qreal value) {
  self->accuracy = value;
}
