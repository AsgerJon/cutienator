//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qscatterdataitem.h, Qt 6.12.0. Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qscatterdataitem.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtCore/qlist.h>

//  QScatterDataItem::QScatterDataItem()
extern "C" Q_DECL_EXPORT
QScatterDataItem *ritual_ZN16QScatterDataItemC1Ev() {
  return new QScatterDataItem();
}

//  QScatterDataItem::QScatterDataItem(QVector3D position)
extern "C" Q_DECL_EXPORT
QScatterDataItem *ritual_ZN16QScatterDataItemC1E9QVector3D(
    const QVector3D *position) {
  return new QScatterDataItem(*position);
}

//  QScatterDataItem::QScatterDataItem(float x, float y, float z)
extern "C" Q_DECL_EXPORT
QScatterDataItem *ritual_ZN16QScatterDataItemC1Efff(
    float x,
    float y,
    float z) {
  return new QScatterDataItem(x, y, z);
}

//  QScatterDataItem::QScatterDataItem(QVector3D position, const QQuaternion
//      &rotation)
extern "C" Q_DECL_EXPORT
QScatterDataItem *ritual_ZN16QScatterDataItemC1E9QVector3DRK11QQuaternion(
    const QVector3D *position,
    const QQuaternion *rotation) {
  return new QScatterDataItem(*position, *rotation);
}

//  void QScatterDataItem::setPosition(QVector3D pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatterDataItem11setPositionE9QVector3D(
    QScatterDataItem *self,
    const QVector3D *pos) {
  self->setPosition(*pos);
}

//  QVector3D QScatterDataItem::position() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK16QScatterDataItem8positionEv(
    const QScatterDataItem *self) {
  return new QVector3D(self->position());
}

//  void QScatterDataItem::setRotation(const QQuaternion &rot)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatterDataItem11setRotationERK11QQuaternion(
    QScatterDataItem *self,
    const QQuaternion *rot) {
  self->setRotation(*rot);
}

//  QQuaternion QScatterDataItem::rotation() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK16QScatterDataItem8rotationEv(
    const QScatterDataItem *self) {
  return new QQuaternion(self->rotation());
}

//  void QScatterDataItem::setX(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatterDataItem4setXEf(
    QScatterDataItem *self,
    float value) {
  self->setX(value);
}

//  void QScatterDataItem::setY(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatterDataItem4setYEf(
    QScatterDataItem *self,
    float value) {
  self->setY(value);
}

//  void QScatterDataItem::setZ(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatterDataItem4setZEf(
    QScatterDataItem *self,
    float value) {
  self->setZ(value);
}

//  float QScatterDataItem::x() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK16QScatterDataItem1xEv(const QScatterDataItem *self) {
  return self->x();
}

//  float QScatterDataItem::y() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK16QScatterDataItem1yEv(const QScatterDataItem *self) {
  return self->y();
}

//  float QScatterDataItem::z() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK16QScatterDataItem1zEv(const QScatterDataItem *self) {
  return self->z();
}

//  QScatterDataItem::~QScatterDataItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatterDataItemD1Ev(QScatterDataItem *self) {
  delete self;
}

//  QList<QScatterDataItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QScatterDataItem> *ritual_list_make_QScatterDataItem() {
  return new QList<QScatterDataItem>();
}

//  void QList<QScatterDataItem>::append(const QScatterDataItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QScatterDataItem(
    QList<QScatterDataItem> *self,
    const QScatterDataItem *element) {
  self->append(*element);
}

//  qsizetype QList<QScatterDataItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QScatterDataItem(
    const QList<QScatterDataItem> *self) {
  return self->size();
}

//  const QScatterDataItem &QList<QScatterDataItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QScatterDataItem *ritual_list_at_QScatterDataItem(
    const QList<QScatterDataItem> *self,
    long long index) {
  return new QScatterDataItem(self->at(index));
}

//  QList<QScatterDataItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QScatterDataItem(QList<QScatterDataItem> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  QScatterDataItem::QScatterDataItem(const QScatterDataItem &other)
extern "C" Q_DECL_EXPORT
QScatterDataItem *ritual_ZN16QScatterDataItemC1ERKS_(
    const QScatterDataItem *other) {
  return new QScatterDataItem(*other);
}

//  reads the data member QVector3D QScatterDataItem::m_position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16QScatterDataItem10m_position(
    QScatterDataItem *self) {
  return &self->m_position;
}

//  writes the data member QVector3D QScatterDataItem::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_16QScatterDataItem10m_position(
    QScatterDataItem *self,
    const QVector3D *value) {
  self->m_position = *value;
}

//  reads the data member QQuaternion QScatterDataItem::m_rotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_16QScatterDataItem10m_rotation(
    QScatterDataItem *self) {
  return &self->m_rotation;
}

//  writes the data member QQuaternion QScatterDataItem::m_rotation
extern "C" Q_DECL_EXPORT
void ritual_set_16QScatterDataItem10m_rotation(
    QScatterDataItem *self,
    const QQuaternion *value) {
  self->m_rotation = *value;
}

//  reads the data member quintptr QScatterDataItem::reserved
extern "C" Q_DECL_EXPORT
quintptr ritual_get_16QScatterDataItem8reserved(QScatterDataItem *self) {
  return self->reserved;
}

//  writes the data member quintptr QScatterDataItem::reserved
extern "C" Q_DECL_EXPORT
void ritual_set_16QScatterDataItem8reserved(
    QScatterDataItem *self,
    quintptr value) {
  self->reserved = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  the QMetaType of QScatterDataItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScatterDataItem() {
  return new QMetaType(QMetaType::fromType<QScatterDataItem>());
}

//  the QMetaType of QList<QScatterDataItem>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QScatterDataItem() {
  return new QMetaType(QMetaType::fromType<QList<QScatterDataItem>>());
}

//  the QMetaSequence of QList<QScatterDataItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QScatterDataItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QScatterDataItem>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
