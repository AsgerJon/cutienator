//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/qbardataitem.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtDataVisualization/qbardataitem.h>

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

//  QBarDataItem::QBarDataItem(const QBarDataItem &other)
extern "C" Q_DECL_EXPORT
QBarDataItem *ritual_ZN12QBarDataItemC1ERKS_(const QBarDataItem *other) {
  return new QBarDataItem(*other);
}

//  QBarDataItem::~QBarDataItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBarDataItemD1Ev(QBarDataItem *self) {
  delete self;
}

//  QBarDataItem &QBarDataItem::operator=(const QBarDataItem &other)
extern "C" Q_DECL_EXPORT
QBarDataItem *ritual_ZN12QBarDataItemaSERKS_(
    QBarDataItem *self,
    const QBarDataItem *other) {
  return &(self->operator=(*other));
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

//  void QBarDataItem::createExtraData()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBarDataItem15createExtraDataEv(QBarDataItem *self) {
  self->createExtraData();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QBarDataItemPrivate * QBarDataItem::d_ptr
extern "C" Q_DECL_EXPORT
QBarDataItemPrivate *ritual_get_12QBarDataItem5d_ptr(QBarDataItem *self) {
  return self->d_ptr;
}

//  writes the data member QBarDataItemPrivate * QBarDataItem::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_12QBarDataItem5d_ptr(
    QBarDataItem *self,
    QBarDataItemPrivate *value) {
  self->d_ptr = value;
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBarDataItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBarDataItem() {
  return new QMetaType(QMetaType::fromType<QBarDataItem>());
}
