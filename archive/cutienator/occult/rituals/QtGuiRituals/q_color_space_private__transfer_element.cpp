//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcolorspace_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcolorspace_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QColorSpacePrivate::TransferElement::~TransferElement()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QColorSpacePrivate15TransferElementD1Ev(
    QColorSpacePrivate::TransferElement *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QColorSpacePrivate::TransferElement::TransferElement()
extern "C" Q_DECL_EXPORT
QColorSpacePrivate::TransferElement *ritual_ZN18QColorSpacePrivate15TransferElementC1Ev() {
  return new QColorSpacePrivate::TransferElement();
}

//  QColorSpacePrivate::TransferElement::TransferElement(const
//      QColorSpacePrivate::TransferElement &other)
extern "C" Q_DECL_EXPORT
QColorSpacePrivate::TransferElement *ritual_ZN18QColorSpacePrivate15TransferElementC1ERKS0_(
    const QColorSpacePrivate::TransferElement *other) {
  return new QColorSpacePrivate::TransferElement(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QColorSpacePrivate::TransferElement, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QColorSpacePrivate_TransferElement() {
  return new QMetaType(QMetaType::fromType<QColorSpacePrivate::TransferElement>());
}
