//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qbardataitem.h, Qt 6.12.0. Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qbardataitem.h>
#include <QtCore/qlist.h>

//  QBarDataItem::QBarDataItem()
extern "C" Q_DECL_EXPORT
QBarDataItem *ritual_ZN12QBarDataItemC1Ev() {
  return new QBarDataItem();
}

//  QBarDataItem::QBarDataItem(float value)
extern "C" Q_DECL_EXPORT
QBarDataItem *ritual_ZN12QBarDataItemC1Ef(float value) {
  return new QBarDataItem(value);
}

//  QBarDataItem::QBarDataItem(float value, float angle)
extern "C" Q_DECL_EXPORT
QBarDataItem *ritual_ZN12QBarDataItemC1Eff(float value, float angle) {
  return new QBarDataItem(value, angle);
}

//  void QBarDataItem::setValue(float val)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBarDataItem8setValueEf(QBarDataItem *self, float val) {
  self->setValue(val);
}

//  float QBarDataItem::value() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK12QBarDataItem5valueEv(const QBarDataItem *self) {
  return self->value();
}

//  void QBarDataItem::setRotation(float angle)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBarDataItem11setRotationEf(
    QBarDataItem *self,
    float angle) {
  self->setRotation(angle);
}

//  float QBarDataItem::rotation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK12QBarDataItem8rotationEv(const QBarDataItem *self) {
  return self->rotation();
}

//  QBarDataItem::~QBarDataItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBarDataItemD1Ev(QBarDataItem *self) {
  delete self;
}

//  QList<QBarDataItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QBarDataItem> *ritual_list_make_QBarDataItem() {
  return new QList<QBarDataItem>();
}

//  void QList<QBarDataItem>::append(const QBarDataItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QBarDataItem(
    QList<QBarDataItem> *self,
    const QBarDataItem *element) {
  self->append(*element);
}

//  qsizetype QList<QBarDataItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QBarDataItem(const QList<QBarDataItem> *self) {
  return self->size();
}

//  const QBarDataItem &QList<QBarDataItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QBarDataItem *ritual_list_at_QBarDataItem(
    const QList<QBarDataItem> *self,
    long long index) {
  return new QBarDataItem(self->at(index));
}

//  QList<QBarDataItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QBarDataItem(QList<QBarDataItem> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  QBarDataItem::QBarDataItem(const QBarDataItem &other)
extern "C" Q_DECL_EXPORT
QBarDataItem *ritual_ZN12QBarDataItemC1ERKS_(const QBarDataItem *other) {
  return new QBarDataItem(*other);
}

//  reads the data member float QBarDataItem::m_value
extern "C" Q_DECL_EXPORT
float ritual_get_12QBarDataItem7m_value(QBarDataItem *self) {
  return self->m_value;
}

//  writes the data member float QBarDataItem::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_12QBarDataItem7m_value(QBarDataItem *self, float value) {
  self->m_value = value;
}

//  reads the data member float QBarDataItem::m_angle
extern "C" Q_DECL_EXPORT
float ritual_get_12QBarDataItem7m_angle(QBarDataItem *self) {
  return self->m_angle;
}

//  writes the data member float QBarDataItem::m_angle
extern "C" Q_DECL_EXPORT
void ritual_set_12QBarDataItem7m_angle(QBarDataItem *self, float value) {
  self->m_angle = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  QList<QList<QBarDataItem>>::QList()
extern "C" Q_DECL_EXPORT
QList<QList<QBarDataItem>> *ritual_list_make_QList_QBarDataItem() {
  return new QList<QList<QBarDataItem>>();
}

//  void QList<QList<QBarDataItem>>::append(const QList<QBarDataItem> &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QList_QBarDataItem(
    QList<QList<QBarDataItem>> *self,
    const QList<QBarDataItem> *element) {
  self->append(*element);
}

//  qsizetype QList<QList<QBarDataItem>>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QList_QBarDataItem(
    const QList<QList<QBarDataItem>> *self) {
  return self->size();
}

//  const QList<QBarDataItem> &QList<QList<QBarDataItem>>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QList<QBarDataItem> *ritual_list_at_QList_QBarDataItem(
    const QList<QList<QBarDataItem>> *self,
    long long index) {
  return new QList<QBarDataItem>(self->at(index));
}

//  QList<QList<QBarDataItem>>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QList_QBarDataItem(QList<QList<QBarDataItem>> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  the QMetaType of QBarDataItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBarDataItem() {
  return new QMetaType(QMetaType::fromType<QBarDataItem>());
}

//  the QMetaType of QList<QBarDataItem>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QBarDataItem() {
  return new QMetaType(QMetaType::fromType<QList<QBarDataItem>>());
}

//  the QMetaSequence of QList<QBarDataItem>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QBarDataItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QBarDataItem>>());
}

//  the QMetaType of QList<QList<QBarDataItem>>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QList_QBarDataItem() {
  return new QMetaType(QMetaType::fromType<QList<QList<QBarDataItem>>>());
}

//  the QMetaSequence of QList<QList<QBarDataItem>>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QList_QBarDataItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QList<QBarDataItem>>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
