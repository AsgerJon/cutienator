//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterengineutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCCachedPathFillProperties::~QCCachedPathFillProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCCachedPathFillPropertiesD1Ev(
    QCCachedPathFillProperties *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCCachedPathFillProperties::QCCachedPathFillProperties()
extern "C" Q_DECL_EXPORT
QCCachedPathFillProperties *ritual_ZN26QCCachedPathFillPropertiesC1Ev() {
  return new QCCachedPathFillProperties();
}

//  QCCachedPathFillProperties::QCCachedPathFillProperties(const
//      QCCachedPathFillProperties &other)
extern "C" Q_DECL_EXPORT
QCCachedPathFillProperties *ritual_ZN26QCCachedPathFillPropertiesC1ERKS_(
    const QCCachedPathFillProperties *other) {
  return new QCCachedPathFillProperties(*other);
}

//  reads the data member float QCCachedPathFillProperties::antialias
extern "C" Q_DECL_EXPORT
float ritual_get_26QCCachedPathFillProperties9antialias(
    QCCachedPathFillProperties *self) {
  return self->antialias;
}

//  writes the data member float QCCachedPathFillProperties::antialias
extern "C" Q_DECL_EXPORT
void ritual_set_26QCCachedPathFillProperties9antialias(
    QCCachedPathFillProperties *self,
    float value) {
  self->antialias = value;
}

//  reads the data member int QCCachedPathFillProperties::renderHints
extern "C" Q_DECL_EXPORT
int ritual_get_26QCCachedPathFillProperties11renderHints(
    QCCachedPathFillProperties *self) {
  return self->renderHints;
}

//  writes the data member int QCCachedPathFillProperties::renderHints
extern "C" Q_DECL_EXPORT
void ritual_set_26QCCachedPathFillProperties11renderHints(
    QCCachedPathFillProperties *self,
    int value) {
  self->renderHints = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCCachedPathFillProperties, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCCachedPathFillProperties() {
  return new QMetaType(QMetaType::fromType<QCCachedPathFillProperties>());
}
