//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qabstractseries.h, Qt 6.12.0. Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qabstractseries.h>
#include <QtGui/qcolor.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

//  QLegendData::QLegendData()
extern "C" Q_DECL_EXPORT
QLegendData *ritual_ZN11QLegendDataC1Ev() {
  return new QLegendData();
}

//  QLegendData::QLegendData(const QLegendData &other)
extern "C" Q_DECL_EXPORT
QLegendData *ritual_ZN11QLegendDataC1ERKS_(const QLegendData *other) {
  return new QLegendData(*other);
}

//  QLegendData::~QLegendData()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QLegendDataD1Ev(QLegendData *self) {
  delete self;
}

//  reads the data member QColor QLegendData::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_11QLegendData5color(QLegendData *self) {
  return &self->color;
}

//  writes the data member QColor QLegendData::color
extern "C" Q_DECL_EXPORT
void ritual_set_11QLegendData5color(QLegendData *self, const QColor *value) {
  self->color = *value;
}

//  reads the data member QColor QLegendData::borderColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_11QLegendData11borderColor(QLegendData *self) {
  return &self->borderColor;
}

//  writes the data member QColor QLegendData::borderColor
extern "C" Q_DECL_EXPORT
void ritual_set_11QLegendData11borderColor(
    QLegendData *self,
    const QColor *value) {
  self->borderColor = *value;
}

//  reads the data member QString QLegendData::label
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QLegendData5label(QLegendData *self) {
  return new QString(self->label);
}

//  writes the data member QString QLegendData::label
extern "C" Q_DECL_EXPORT
void ritual_set_11QLegendData5label(
    QLegendData *self,
    const QString *value) {
  self->label = *value;
}

//  the QMetaType of QLegendData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLegendData() {
  return new QMetaType(QMetaType::fromType<QLegendData>());
}

//  the meta-object moc wrote for QLegendData, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QLegendData() {
  return &QLegendData::staticMetaObject;
}

//  QList<QLegendData>::QList()
extern "C" Q_DECL_EXPORT
QList<QLegendData> *ritual_list_make_QLegendData() {
  return new QList<QLegendData>();
}

//  void QList<QLegendData>::append(const QLegendData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLegendData(
    QList<QLegendData> *self,
    const QLegendData *element) {
  self->append(*element);
}

//  qsizetype QList<QLegendData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLegendData(const QList<QLegendData> *self) {
  return self->size();
}

//  const QLegendData &QList<QLegendData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QLegendData *ritual_list_at_QLegendData(
    const QList<QLegendData> *self,
    long long index) {
  return new QLegendData(self->at(index));
}

//  QList<QLegendData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLegendData(QList<QLegendData> *self) {
  delete self;
}

//  the QMetaType of QList<QLegendData>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QLegendData() {
  return new QMetaType(QMetaType::fromType<QList<QLegendData>>());
}

//  the QMetaSequence of QList<QLegendData>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QLegendData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QLegendData>>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
