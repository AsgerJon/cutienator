//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/qscatterdataitem.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtDataVisualization/qscatterdataitem.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtCore/qlist.h>

//  QScatterDataItem::QScatterDataItem()
extern "C" Q_DECL_EXPORT
QScatterDataItem *ritual_ZN16QScatterDataItemC1Ev() {
  return new QScatterDataItem();
}

//  QScatterDataItem::QScatterDataItem(const QVector3D &position)
extern "C" Q_DECL_EXPORT
QScatterDataItem *ritual_ZN16QScatterDataItemC1ERK9QVector3D(
    const QVector3D *position) {
  return new QScatterDataItem(*position);
}

//  QScatterDataItem::QScatterDataItem(const QVector3D &position, const
//      QQuaternion &rotation)
extern "C" Q_DECL_EXPORT
QScatterDataItem *ritual_ZN16QScatterDataItemC1ERK9QVector3DRK11QQuaternion(
    const QVector3D *position,
    const QQuaternion *rotation) {
  return new QScatterDataItem(*position, *rotation);
}

//  QScatterDataItem::QScatterDataItem(const QScatterDataItem &other)
extern "C" Q_DECL_EXPORT
QScatterDataItem *ritual_ZN16QScatterDataItemC1ERKS_(
    const QScatterDataItem *other) {
  return new QScatterDataItem(*other);
}

//  QScatterDataItem::~QScatterDataItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatterDataItemD1Ev(QScatterDataItem *self) {
  delete self;
}

//  QScatterDataItem &QScatterDataItem::operator=(const QScatterDataItem
//      &other)
extern "C" Q_DECL_EXPORT
QScatterDataItem *ritual_ZN16QScatterDataItemaSERKS_(
    QScatterDataItem *self,
    const QScatterDataItem *other) {
  return &(self->operator=(*other));
}

//  void QScatterDataItem::setPosition(const QVector3D &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatterDataItem11setPositionERK9QVector3D(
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

//  void QScatterDataItem::createExtraData()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatterDataItem15createExtraDataEv(QScatterDataItem *self) {
  self->createExtraData();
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

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QScatterDataItemPrivate * QScatterDataItem::d_ptr
extern "C" Q_DECL_EXPORT
QScatterDataItemPrivate *ritual_get_16QScatterDataItem5d_ptr(
    QScatterDataItem *self) {
  return self->d_ptr;
}

//  writes the data member QScatterDataItemPrivate * QScatterDataItem::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_16QScatterDataItem5d_ptr(
    QScatterDataItem *self,
    QScatterDataItemPrivate *value) {
  self->d_ptr = value;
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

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
