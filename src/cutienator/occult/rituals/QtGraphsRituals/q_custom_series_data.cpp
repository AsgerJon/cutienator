//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QCustomSeriesData in
//  QtGraphs/private/qcustomseriesdata_p.h and exports none of its
//  functions. The public QCustomSeries::dataItems hands its objects to a
//  program: an eldritch class. 'data' and 'setData' go through the property
//  Qt gives the object for QML, so nothing here needs that header: what is
//  built on QObject alone is a QObject at the same address.
#include <QtGraphs/qgraphsglobal.h>
#if QT_CONFIG(graphs_2d) && QT_CONFIG(graphs_2d_custom)
#include <QtGraphs/QtGraphs>
#include <QtCore/qlist.h>
#include <QtCore/qobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtGraphs/qcustomseries.h>

//  QVariantMap QCustomSeriesData::data() const
extern "C" Q_DECL_EXPORT
QVariantMap *ritual_cute_custom_series_data_data(const QObject *self) {
  return new QVariantMap(self->property("data").toMap());
}

//  void QCustomSeriesData::setData(const QVariantMap &newData)
extern "C" Q_DECL_EXPORT
void ritual_cute_custom_series_data_set_data(
    QObject *self,
    const QVariantMap *newData) {
  self->setProperty("data", *newData);
}

//  QList<QCustomSeriesData *>::QList()
extern "C" Q_DECL_EXPORT
QList<QCustomSeriesData *> *ritual_cute_list_make_custom_series_data() {
  return new QList<QCustomSeriesData *>();
}

//  the QMetaType of QList<QCustomSeriesData *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_list_meta_type_custom_series_data() {
  return new QMetaType(
      QMetaType::fromType<QList<QCustomSeriesData *>>());
}

//  the QMetaSequence of QList<QCustomSeriesData *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_list_meta_sequence_custom_series_data() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QCustomSeriesData *>>());
}

//  void QList<QCustomSeriesData *>::append(QCustomSeriesData *value)
extern "C" Q_DECL_EXPORT
void ritual_cute_list_add_custom_series_data(
    QList<QCustomSeriesData *> *self,
    QCustomSeriesData *element) {
  self->append(element);
}

//  qsizetype QList<QCustomSeriesData *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_list_size_custom_series_data(
    const QList<QCustomSeriesData *> *self) {
  return self->size();
}

//  QCustomSeriesData *QList<QCustomSeriesData *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCustomSeriesData *ritual_cute_list_at_custom_series_data(
    const QList<QCustomSeriesData *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QCustomSeriesData *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_list_drop_custom_series_data(
    QList<QCustomSeriesData *> *self) {
  delete self;
}

#endif  // QT_CONFIG(graphs_2d) && QT_CONFIG(graphs_2d_custom)
