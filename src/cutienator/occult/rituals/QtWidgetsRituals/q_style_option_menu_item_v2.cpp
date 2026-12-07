//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionMenuItemV2::QStyleOptionMenuItemV2()
extern "C" Q_DECL_EXPORT
QStyleOptionMenuItemV2 *ritual_ZN22QStyleOptionMenuItemV2C1Ev() {
  return new QStyleOptionMenuItemV2();
}

//  QStyleOptionMenuItemV2::QStyleOptionMenuItemV2(const
//      QStyleOptionMenuItemV2 &other)
extern "C" Q_DECL_EXPORT
QStyleOptionMenuItemV2 *ritual_ZN22QStyleOptionMenuItemV2C1ERKS_(
    const QStyleOptionMenuItemV2 *other) {
  return new QStyleOptionMenuItemV2(*other);
}

//  QStyleOptionMenuItemV2 &QStyleOptionMenuItemV2::operator=(const
//      QStyleOptionMenuItemV2 &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionMenuItemV2 *ritual_ZN22QStyleOptionMenuItemV2aSERKS_(
    QStyleOptionMenuItemV2 *self,
    const QStyleOptionMenuItemV2 *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionMenuItemV2::QStyleOptionMenuItemV2(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionMenuItemV2 *ritual_ZN22QStyleOptionMenuItemV2C1Ei(int version) {
  return new QStyleOptionMenuItemV2(version);
}

//  QStyleOptionMenuItemV2::~QStyleOptionMenuItemV2()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QStyleOptionMenuItemV2D1Ev(QStyleOptionMenuItemV2 *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QStyleOptionMenuItemV2::mouseDown
extern "C" Q_DECL_EXPORT
bool ritual_get_22QStyleOptionMenuItemV29mouseDown(
    QStyleOptionMenuItemV2 *self) {
  return self->mouseDown;
}

//  writes the data member bool QStyleOptionMenuItemV2::mouseDown
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionMenuItemV29mouseDown(
    QStyleOptionMenuItemV2 *self,
    bool value) {
  self->mouseDown = value;
}

//  reads the data member int QStyleOptionMenuItemV2::unused
extern "C" Q_DECL_EXPORT
int ritual_get_22QStyleOptionMenuItemV26unused(
    QStyleOptionMenuItemV2 *self) {
  return self->unused;
}

//  writes the data member int QStyleOptionMenuItemV2::unused
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionMenuItemV26unused(
    QStyleOptionMenuItemV2 *self,
    int value) {
  self->unused = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleOptionMenuItemV2, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionMenuItemV2() {
  return new QMetaType(QMetaType::fromType<QStyleOptionMenuItemV2>());
}
