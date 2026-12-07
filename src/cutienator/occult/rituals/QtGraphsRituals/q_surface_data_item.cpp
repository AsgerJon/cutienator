//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qsurfacedataitem.h, Qt 6.12.0. Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qsurfacedataitem.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qlist.h>

//  QSurfaceDataItem::QSurfaceDataItem()
extern "C" Q_DECL_EXPORT
QSurfaceDataItem *ritual_ZN16QSurfaceDataItemC1Ev() {
  return new QSurfaceDataItem();
}

//  QSurfaceDataItem::QSurfaceDataItem(QVector3D position)
extern "C" Q_DECL_EXPORT
QSurfaceDataItem *ritual_ZN16QSurfaceDataItemC1E9QVector3D(
    const QVector3D *position) {
  return new QSurfaceDataItem(*position);
}

//  QSurfaceDataItem::QSurfaceDataItem(float x, float y, float z)
extern "C" Q_DECL_EXPORT
QSurfaceDataItem *ritual_ZN16QSurfaceDataItemC1Efff(
    float x,
    float y,
    float z) {
  return new QSurfaceDataItem(x, y, z);
}

//  void QSurfaceDataItem::setPosition(QVector3D pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurfaceDataItem11setPositionE9QVector3D(
    QSurfaceDataItem *self,
    const QVector3D *pos) {
  self->setPosition(*pos);
}

//  QVector3D QSurfaceDataItem::position() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK16QSurfaceDataItem8positionEv(
    const QSurfaceDataItem *self) {
  return new QVector3D(self->position());
}

//  void QSurfaceDataItem::setX(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurfaceDataItem4setXEf(
    QSurfaceDataItem *self,
    float value) {
  self->setX(value);
}

//  void QSurfaceDataItem::setY(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurfaceDataItem4setYEf(
    QSurfaceDataItem *self,
    float value) {
  self->setY(value);
}

//  void QSurfaceDataItem::setZ(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurfaceDataItem4setZEf(
    QSurfaceDataItem *self,
    float value) {
  self->setZ(value);
}

//  float QSurfaceDataItem::x() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK16QSurfaceDataItem1xEv(const QSurfaceDataItem *self) {
  return self->x();
}

//  float QSurfaceDataItem::y() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK16QSurfaceDataItem1yEv(const QSurfaceDataItem *self) {
  return self->y();
}

//  float QSurfaceDataItem::z() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK16QSurfaceDataItem1zEv(const QSurfaceDataItem *self) {
  return self->z();
}

//  QSurfaceDataItem::~QSurfaceDataItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurfaceDataItemD1Ev(QSurfaceDataItem *self) {
  delete self;
}

//  QList<QSurfaceDataItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QSurfaceDataItem> *ritual_list_make_QSurfaceDataItem() {
  return new QList<QSurfaceDataItem>();
}

//  void QList<QSurfaceDataItem>::append(const QSurfaceDataItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSurfaceDataItem(
    QList<QSurfaceDataItem> *self,
    const QSurfaceDataItem *element) {
  self->append(*element);
}

//  qsizetype QList<QSurfaceDataItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSurfaceDataItem(
    const QList<QSurfaceDataItem> *self) {
  return self->size();
}

//  const QSurfaceDataItem &QList<QSurfaceDataItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSurfaceDataItem *ritual_list_at_QSurfaceDataItem(
    const QList<QSurfaceDataItem> *self,
    long long index) {
  return new QSurfaceDataItem(self->at(index));
}

//  QList<QSurfaceDataItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSurfaceDataItem(QList<QSurfaceDataItem> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  QSurfaceDataItem::QSurfaceDataItem(const QSurfaceDataItem &other)
extern "C" Q_DECL_EXPORT
QSurfaceDataItem *ritual_ZN16QSurfaceDataItemC1ERKS_(
    const QSurfaceDataItem *other) {
  return new QSurfaceDataItem(*other);
}

//  reads the data member QVector3D QSurfaceDataItem::m_position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16QSurfaceDataItem10m_position(
    QSurfaceDataItem *self) {
  return &self->m_position;
}

//  writes the data member QVector3D QSurfaceDataItem::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_16QSurfaceDataItem10m_position(
    QSurfaceDataItem *self,
    const QVector3D *value) {
  self->m_position = *value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  QList<QList<QSurfaceDataItem>>::QList()
extern "C" Q_DECL_EXPORT
QList<QList<QSurfaceDataItem>> *ritual_list_make_QList_QSurfaceDataItem() {
  return new QList<QList<QSurfaceDataItem>>();
}

//  void QList<QList<QSurfaceDataItem>>::append(const QList<QSurfaceDataItem>
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QList_QSurfaceDataItem(
    QList<QList<QSurfaceDataItem>> *self,
    const QList<QSurfaceDataItem> *element) {
  self->append(*element);
}

//  qsizetype QList<QList<QSurfaceDataItem>>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QList_QSurfaceDataItem(
    const QList<QList<QSurfaceDataItem>> *self) {
  return self->size();
}

//  const QList<QSurfaceDataItem>
//      &QList<QList<QSurfaceDataItem>>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QList<QSurfaceDataItem> *ritual_list_at_QList_QSurfaceDataItem(
    const QList<QList<QSurfaceDataItem>> *self,
    long long index) {
  return new QList<QSurfaceDataItem>(self->at(index));
}

//  QList<QList<QSurfaceDataItem>>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QList_QSurfaceDataItem(
    QList<QList<QSurfaceDataItem>> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  the QMetaType of QSurfaceDataItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSurfaceDataItem() {
  return new QMetaType(QMetaType::fromType<QSurfaceDataItem>());
}

//  the QMetaType of QList<QSurfaceDataItem>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSurfaceDataItem() {
  return new QMetaType(QMetaType::fromType<QList<QSurfaceDataItem>>());
}

//  the QMetaSequence of QList<QSurfaceDataItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSurfaceDataItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSurfaceDataItem>>());
}

//  the QMetaType of QList<QList<QSurfaceDataItem>>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QList_QSurfaceDataItem() {
  return new QMetaType(QMetaType::fromType<QList<QList<QSurfaceDataItem>>>());
}

//  the QMetaSequence of QList<QList<QSurfaceDataItem>>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QList_QSurfaceDataItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QList<QSurfaceDataItem>>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
