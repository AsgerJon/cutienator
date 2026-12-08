//  Written by dev_tooling.RitualGenerator from the records of
//  QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qstylekitstyle_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLabsStyleKit/qtlabsstylekitexports.h>
#include <QtLabsStyleKit/private/qqstylekitglobal_p.h>
#if 1
#include <QtLabsStyleKit/private/qqstylekitglobal_p.h>
#include <QtLabsStyleKit/QtLabsStyleKit>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsStyleKit/private/qstylekitstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool operator==(const ItemViewCell &l, const ItemViewCell &r)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN21QStyleKitStylePrivate13SubElementKey12ItemViewCellES3_(
    const QStyleKitStylePrivate::SubElementKey::ItemViewCell *l,
    const QStyleKitStylePrivate::SubElementKey::ItemViewCell *r) {
  return operator==(*l, *r);
}

//  QStyleKitStylePrivate::SubElementKey::ItemViewCell::ItemViewCell()
extern "C" Q_DECL_EXPORT
QStyleKitStylePrivate::SubElementKey::ItemViewCell *ritual_ZN21QStyleKitStylePrivate13SubElementKey12ItemViewCellC1Ev() {
  return new QStyleKitStylePrivate::SubElementKey::ItemViewCell();
}

//  reads the data member const void *
//      QStyleKitStylePrivate::SubElementKey::ItemViewCell::model
extern "C" Q_DECL_EXPORT
const void *ritual_get_21QStyleKitStylePrivate13SubElementKey12ItemViewCell5model(
    QStyleKitStylePrivate::SubElementKey::ItemViewCell *self) {
  return self->model;
}

//  writes the data member const void *
//      QStyleKitStylePrivate::SubElementKey::ItemViewCell::model
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate13SubElementKey12ItemViewCell5model(
    QStyleKitStylePrivate::SubElementKey::ItemViewCell *self,
    const void *value) {
  self->model = value;
}

//  reads the data member quintptr
//      QStyleKitStylePrivate::SubElementKey::ItemViewCell::internalId
extern "C" Q_DECL_EXPORT
quintptr ritual_get_21QStyleKitStylePrivate13SubElementKey12ItemViewCell10internalId(
    QStyleKitStylePrivate::SubElementKey::ItemViewCell *self) {
  return self->internalId;
}

//  writes the data member quintptr
//      QStyleKitStylePrivate::SubElementKey::ItemViewCell::internalId
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate13SubElementKey12ItemViewCell10internalId(
    QStyleKitStylePrivate::SubElementKey::ItemViewCell *self,
    quintptr value) {
  self->internalId = value;
}

//  reads the data member int
//      QStyleKitStylePrivate::SubElementKey::ItemViewCell::row
extern "C" Q_DECL_EXPORT
int ritual_get_21QStyleKitStylePrivate13SubElementKey12ItemViewCell3row(
    QStyleKitStylePrivate::SubElementKey::ItemViewCell *self) {
  return self->row;
}

//  writes the data member int
//      QStyleKitStylePrivate::SubElementKey::ItemViewCell::row
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate13SubElementKey12ItemViewCell3row(
    QStyleKitStylePrivate::SubElementKey::ItemViewCell *self,
    int value) {
  self->row = value;
}

//  reads the data member int
//      QStyleKitStylePrivate::SubElementKey::ItemViewCell::column
extern "C" Q_DECL_EXPORT
int ritual_get_21QStyleKitStylePrivate13SubElementKey12ItemViewCell6column(
    QStyleKitStylePrivate::SubElementKey::ItemViewCell *self) {
  return self->column;
}

//  writes the data member int
//      QStyleKitStylePrivate::SubElementKey::ItemViewCell::column
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate13SubElementKey12ItemViewCell6column(
    QStyleKitStylePrivate::SubElementKey::ItemViewCell *self,
    int value) {
  self->column = value;
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if 1

//  QStyleKitStylePrivate::SubElementKey::ItemViewCell::~ItemViewCell()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QStyleKitStylePrivate13SubElementKey12ItemViewCellD1Ev(
    QStyleKitStylePrivate::SubElementKey::ItemViewCell *self) {
  delete self;
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if 1

//  the QMetaType of QStyleKitStylePrivate::SubElementKey::ItemViewCell, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleKitStylePrivate_SubElementKey_ItemViewCell() {
  return new QMetaType(QMetaType::fromType<QStyleKitStylePrivate::SubElementKey::ItemViewCell>());
}

#endif  // 1
