//  Written by dev_tooling.RitualGenerator from the records of
//  QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitglobal_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLabsStyleKit/private/qqstylekitglobal_p.h>
#include <QtLabsStyleKit/QtLabsStyleKit>

//  QQStyleKitPropertyGroupSpace::~QQStyleKitPropertyGroupSpace()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQStyleKitPropertyGroupSpaceD1Ev(
    QQStyleKitPropertyGroupSpace *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQStyleKitPropertyGroupSpace::QQStyleKitPropertyGroupSpace()
extern "C" Q_DECL_EXPORT
QQStyleKitPropertyGroupSpace *ritual_ZN28QQStyleKitPropertyGroupSpaceC1Ev() {
  return new QQStyleKitPropertyGroupSpace();
}

//  QQStyleKitPropertyGroupSpace::QQStyleKitPropertyGroupSpace(const
//      QQStyleKitPropertyGroupSpace &other)
extern "C" Q_DECL_EXPORT
QQStyleKitPropertyGroupSpace *ritual_ZN28QQStyleKitPropertyGroupSpaceC1ERKS_(
    const QQStyleKitPropertyGroupSpace *other) {
  return new QQStyleKitPropertyGroupSpace(*other);
}

//  reads the data member PropertyPathId_t QQStyleKitPropertyGroupSpace::size
extern "C" Q_DECL_EXPORT
PropertyPathId_t ritual_get_28QQStyleKitPropertyGroupSpace4size(
    QQStyleKitPropertyGroupSpace *self) {
  return self->size;
}

//  writes the data member PropertyPathId_t
//      QQStyleKitPropertyGroupSpace::size
extern "C" Q_DECL_EXPORT
void ritual_set_28QQStyleKitPropertyGroupSpace4size(
    QQStyleKitPropertyGroupSpace *self,
    PropertyPathId_t value) {
  self->size = value;
}

//  reads the data member PropertyPathId_t
//      QQStyleKitPropertyGroupSpace::start
extern "C" Q_DECL_EXPORT
PropertyPathId_t ritual_get_28QQStyleKitPropertyGroupSpace5start(
    QQStyleKitPropertyGroupSpace *self) {
  return self->start;
}

//  writes the data member PropertyPathId_t
//      QQStyleKitPropertyGroupSpace::start
extern "C" Q_DECL_EXPORT
void ritual_set_28QQStyleKitPropertyGroupSpace5start(
    QQStyleKitPropertyGroupSpace *self,
    PropertyPathId_t value) {
  self->start = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQStyleKitPropertyGroupSpace, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQStyleKitPropertyGroupSpace() {
  return new QMetaType(QMetaType::fromType<QQStyleKitPropertyGroupSpace>());
}
