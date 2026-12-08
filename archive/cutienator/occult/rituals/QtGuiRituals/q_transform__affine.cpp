//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtransform.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtransform.h>

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QTransform::Affine::~Affine()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTransform6AffineD1Ev(QTransform::Affine *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTransform::Affine, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTransform_Affine() {
  return new QMetaType(QMetaType::fromType<QTransform::Affine>());
}
