//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qquickitem.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitem.h>

//  QQuickItem::ItemChangeData::ItemChangeData(QQuickItem *v)
extern "C" Q_DECL_EXPORT
QQuickItem::ItemChangeData *ritual_ZN10QQuickItem14ItemChangeDataC1EPS_(
    QQuickItem *v) {
  return new QQuickItem::ItemChangeData(v);
}

//  QQuickItem::ItemChangeData::ItemChangeData(QQuickWindow *v)
extern "C" Q_DECL_EXPORT
QQuickItem::ItemChangeData *ritual_ZN10QQuickItem14ItemChangeDataC1EP12QQuickWindow(
    QQuickWindow *v) {
  return new QQuickItem::ItemChangeData(v);
}

//  QQuickItem::ItemChangeData::ItemChangeData(qreal v)
extern "C" Q_DECL_EXPORT
QQuickItem::ItemChangeData *ritual_ZN10QQuickItem14ItemChangeDataC1Ed(
    qreal v) {
  return new QQuickItem::ItemChangeData(v);
}

//  QQuickItem::ItemChangeData::ItemChangeData(bool v)
extern "C" Q_DECL_EXPORT
QQuickItem::ItemChangeData *ritual_ZN10QQuickItem14ItemChangeDataC1Eb(
    bool v) {
  return new QQuickItem::ItemChangeData(v);
}

//  QQuickItem::ItemChangeData::~ItemChangeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickItem14ItemChangeDataD1Ev(
    QQuickItem::ItemChangeData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickItem::ItemChangeData::ItemChangeData(const
//      QQuickItem::ItemChangeData &other)
extern "C" Q_DECL_EXPORT
QQuickItem::ItemChangeData *ritual_ZN10QQuickItem14ItemChangeDataC1ERKS0_(
    const QQuickItem::ItemChangeData *other) {
  return new QQuickItem::ItemChangeData(*other);
}

//  reads the data member QQuickItem * QQuickItem::ItemChangeData::item
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_10QQuickItem14ItemChangeData4item(
    QQuickItem::ItemChangeData *self) {
  return self->item;
}

//  writes the data member QQuickItem * QQuickItem::ItemChangeData::item
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickItem14ItemChangeData4item(
    QQuickItem::ItemChangeData *self,
    QQuickItem *value) {
  self->item = value;
}

//  reads the data member QQuickWindow * QQuickItem::ItemChangeData::window
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_get_10QQuickItem14ItemChangeData6window(
    QQuickItem::ItemChangeData *self) {
  return self->window;
}

//  writes the data member QQuickWindow * QQuickItem::ItemChangeData::window
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickItem14ItemChangeData6window(
    QQuickItem::ItemChangeData *self,
    QQuickWindow *value) {
  self->window = value;
}

//  reads the data member qreal QQuickItem::ItemChangeData::realValue
extern "C" Q_DECL_EXPORT
qreal ritual_get_10QQuickItem14ItemChangeData9realValue(
    QQuickItem::ItemChangeData *self) {
  return self->realValue;
}

//  writes the data member qreal QQuickItem::ItemChangeData::realValue
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickItem14ItemChangeData9realValue(
    QQuickItem::ItemChangeData *self,
    qreal value) {
  self->realValue = value;
}

//  reads the data member bool QQuickItem::ItemChangeData::boolValue
extern "C" Q_DECL_EXPORT
bool ritual_get_10QQuickItem14ItemChangeData9boolValue(
    QQuickItem::ItemChangeData *self) {
  return self->boolValue;
}

//  writes the data member bool QQuickItem::ItemChangeData::boolValue
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickItem14ItemChangeData9boolValue(
    QQuickItem::ItemChangeData *self,
    bool value) {
  self->boolValue = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickItem::ItemChangeData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickItem_ItemChangeData() {
  return new QMetaType(QMetaType::fromType<QQuickItem::ItemChangeData>());
}
